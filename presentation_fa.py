"""Persian chart presentation only; no data, statistics, or SQL changes.
Matplotlib 3.11+ handles right-to-left text natively; older versions need reshaping.
Browser Plotly also handles right-to-left text natively.
"""
import re
import matplotlib
import matplotlib.pyplot as plt
from packaging.version import Version
from matplotlib.text import Text
import arabic_reshaper
from bidi.algorithm import get_display

# Long chart-specific labels first, then reusable region and unit labels.
FA = {
 'Known detection days': 'روزهای دارای شمارش معلوم',
 'Coverage-uncertain days': 'روزهای با پوشش نامطمئن',
 'Overall detection-day coverage': 'پوشش کلی داده\u200cهای روزانه ماهواره\u200cای',
 'Coverage-uncertain days (count)': 'تعداد روزهای با پوشش نامطمئن',
 'Uncertain detection days by region': 'روزهای با پوشش نامطمئن به تفکیک منطقه',
 'Detection coverage after joining weather data': 'پوشش داده\u200cهای ماهواره\u200cای پس از اتصال داده\u200cهای هواشناسی',
 'How the satellite records were filtered for our wildfire study':'مراحل فیلتر ثبت‌های ماهواره‌ای برای مطالعه آتش‌سوزی',
 '1. All satellite detections across the entire country':'۱. همه ثبت‌های ماهواره‌ای در کل کشور',
 '2. Detections within our three chosen regions in each country':'۲. ثبت‌ها در سه منطقه منتخب هر کشور',
 '3. Presumed vegetation-fire detections within those regions (nominal/high confidence)':'۳. ثبت احتمالی آتش پوشش گیاهی با اطمینان معمول یا بالا',
 'Satellite detection records (millions)':'ثبت ماهواره‌ای (میلیون)',
 'Filtering stages':'مراحل فیلتر',
 'Region-day coverage after preparation':'پوشش منطقه-روز پس از آماده‌سازی',
 'country-day coverage uncertain':'پوشش روز کشور نامطمئن',
 'observed detections':'ثبت مشاهده‌شده',
 'zero records in region':'صفر رکورد در منطقه',
 'Record status':'وضعیت رکورد', 'Region-days':'منطقه-روز',
 'Daily primary satellite detection records':'ثبت روزانه منتخب ماهواره‌ای',
 'Monthly mapped burned area (ha)':'مساحت سوخته ماهانه (هکتار)',
 'Number of observations':'تعداد مشاهدات',
 'log10(1 + original value)':'لگاریتم ۱۰ (۱ + مقدار اصلی)',
 'Annual totals by region — black crosses flag uncertain detection coverage':'مجموع سالانه منطقه؛ ضربدر سیاه نشان‌دهنده پوشش نامطمئن',
 'Observed primary detection records (thousands)':'ثبت منتخب مشاهده‌شده (هزار)',
 'Mapped burned area (million ha)':'مساحت سوخته (میلیون هکتار)',
 'Land-cover composition of seven-year mapped burned area':'ترکیب پوشش زمین در مساحت سوخته هفت‌ساله',
 'Share of regional mapped burned hectares (%)':'سهم مساحت سوخته منطقه (درصد)',
 'Source land-cover class':'طبقه پوشش زمین منبع',
 'Shrublands / grasslands':'بوته‌زار و علفزار', 'Croplands':'اراضی کشاورزی', 'Savanna':'ساوانا', 'Forest':'جنگل', 'Other':'سایر',
 'Typical mapped burned area by region and calendar month':'مساحت سوخته معمول به تفکیک منطقه و ماه',
 'Typical mapped burned area (2019–2025)':'مساحت سوخته معمول (۲۰۱۹ تا ۲۰۲۵)',
 'log10(1 + median hectares)':'لگاریتم ۱۰ (۱ + میانه هکتار)',
 'log10(1 + ha)':'لگاریتم ۱۰ (۱ + هکتار)',
 'Median mapped area:':'میانه مساحت:',
 'July 2022 compared with all other Julys (2019–2025)':'مقایسه ژوئیه ۲۰۲۲ با سایر ژوئیه‌ها (۲۰۱۹ تا ۲۰۲۵)',
 'July 2022 (ha)':'ژوئیه ۲۰۲۲ (هکتار)', 'Median of other six Julys (ha)':'میانه شش ژوئیه دیگر (هکتار)',
 'log10(1 + primary detection records)':'لگاریتم ۱۰ (۱ + ثبت منتخب)',
 'log10(1 + mapped hectares)':'لگاریتم ۱۰ (۱ + هکتار سوخته)',
 'Small-fire outcomes within each reporting system — definitions differ':'نتیجه آتش‌های کوچک در نظام گزارش هر نهاد؛ تعریف‌ها متفاوت‌اند',
 'California — CAL FIRE SRA\nRecorded size <10 acres':'کالیفرنیا؛ CAL FIRE SRA\nمساحت ثبت‌شده کمتر از ۱۰ ایکر',
 'British Columbia — eligible full response\nRecorded size <4 ha':'بریتیش کلمبیا؛ پاسخ کامل واجد شرایط\nمساحت کمتر از ۴ هکتار',
 'Victoria — FFMVic reported\nContained around 5-ha threshold':'ویکتوریا؛ FFMVic\nآستانه مهار حدود ۵ هکتار',
 'Percent of reported eligible fires':'درصد آتش‌های گزارش‌شده واجد شرایط',
 'Source fire year':'سال آتش طبق منبع', 'July–June fiscal season':'فصل مالی ژوئیه تا ژوئن', 'July–June fiscal year':'سال مالی ژوئیه تا ژوئن',
 'Documented prevention and land-stewardship activity — distinct program measures':'فعالیت پیشگیری و مدیریت زمین؛ شاخص‌های جداگانه',
 'CAL FIRE and grantees':'CAL FIRE و دریافت‌کنندگان کمک', 'Cultural and prescribed fire program':'برنامه آتش فرهنگی و کنترل‌شده', 'FFMVic planned burn program':'برنامه آتش مدیریت‌شده FFMVic',
 'Prescribed fire treatment (hectares)':'سطح عملیات آتش کنترل‌شده (هکتار)', 'Planned burn treatment (hectares)':'سطح آتش برنامه‌ریزی‌شده (هکتار)',
 'Completed projects (count)':'تعداد پروژه‌های تکمیل‌شده','Reporting year':'سال گزارش',
 'Detection-day coverage after adding all available weather observations':'پوشش روزانه ثبت پس از افزودن داده هوا',
 'Number of calendar days (2,557 weather days in each region)':'تعداد روزهای تقویمی (۲۵۵۷ روز هوا در هر منطقه)',
 'Known or observed-zero detection days':'روز ثبت معلوم یا صفر مشاهده‌شده', 'Coverage-uncertain detection days':'روز پوشش نامطمئن',
 'Mean sampled max temperature (°C)':'میانگین بیشینه دمای نمونه (°C)', 'Sampled max temperature (°C)':'بیشینه دمای نمونه (°C)', 'Mean temperature (°C)':'میانگین دما (°C)',
 'Mean relative humidity (%)':'میانگین رطوبت نسبی (٪)', 'Relative humidity (%)':'رطوبت نسبی (٪)', 'Mean wind speed (m/s)':'میانگین سرعت باد (m/s)', 'Wind speed (m/s)':'سرعت باد (m/s)',
 'Total monthly rainfall (mm)':'مجموع بارش ماهانه (mm)', 'Precipitation (mm)':'بارندگی (mm)',
 'Daily weather and primary satellite detection counts within each region':'ارتباط هوا و شمارش روزانه ثبت منتخب در هر منطقه', 'Before calendar-month adjustment':'قبل از تعدیل ماه تقویمی', 'After calendar-month adjustment':'پس از تعدیل ماه تقویمی',
 'Spearman rank correlation (−1 to +1)':'همبستگی رتبه‌ای اسپیرمن (۱- تا ۱+)', 'Weather variable':'متغیر جوی',
 'Monthly weather and mapped burned area, calendar-month adjusted':'ارتباط هوا و مساحت ماهانه، تعدیل‌شده بر حسب ماه تقویمی',
 'Northwest Territories: 84 monthly weather and burned-area observations':'قلمروهای شمال غربی: ۸۴ مشاهده ماهانه هوا و سطح سوخته',
 'Temperature (°C)':'دما (°C)', 'Humidity (%)':'رطوبت (٪)', 'Rainfall (mm)':'بارش (mm)', 'log10(1 + area)':'لگاریتم ۱۰ (۱ + مساحت)',
 'Northwest Territories: two-month mapped burned area by year':'قلمروهای شمال غربی: مساحت سوخته دوماهه در هر سال', 'May–June':'مه تا ژوئن','July–August':'ژوئیه تا اوت','Seasonal period':'دوره فصلی',
 'California, calendar year':'کالیفرنیا؛ سال تقویمی', 'Victoria, fiscal year':'ویکتوریا؛ سال مالی','agency-specific outcome':'نتیجه مخصوص نهاد','weather context':'زمینه جوی',
 'Reported small-fire share (%)':'سهم آتش کوچک گزارش‌شده (٪)', 'Regional total rainfall (mm)':'مجموع بارش منطقه‌ای (mm)',
 'Seven-year mapped burned area from the verified MySQL join':'مساحت سوخته هفت‌ساله از اتصال تأییدشده MySQL',
 'Mapped burned area (million hectares)':'مساحت سوخته (میلیون هکتار)', 'Mapped burned area (hectares)':'مساحت سوخته (هکتار)', 'Calendar year':'سال تقویمی','Calendar month':'ماه تقویمی','Selected region':'منطقه منتخب','Study region':'منطقه مطالعه',
 'United States':'ایالات متحده','Canada':'کانادا','Australia':'استرالیا','Western Australia':'استرالیای غربی','New South Wales':'نیو ساوت ولز','Northwest Territories':'قلمروهای شمال غربی','British Columbia':'بریتیش کلمبیا','California':'کالیفرنیا','Washington':'واشینگتن','Oregon':'اورگن','Alberta':'آلبرتا','Victoria':'ویکتوریا',
 'distribution':'توزیع','spread':'پراکندگی', 'rho =':'اسپیرمن =',
 'Jan':'ژانویه','Feb':'فوریه','Mar':'مارس','Apr':'آوریل','May':'مه','Jun':'ژوئن','Jul':'ژوئیه','Aug':'اوت','Sep':'سپتامبر','Oct':'اکتبر','Nov':'نوامبر','Dec':'دسامبر',
 'USA':'آمریکا','CAN':'کانادا','AUS':'استرالیا', 'country':'کشور', 'region':'منطقه',
}
# Replace only known English labels; never modify data values or numeric axes.
pattern = re.compile('|'.join(re.escape(x) for x in sorted(FA,key=len, reverse=True)))
def translate_label(s):
    if not isinstance(s,str): return s
    if s in FA:return FA[s]
    # Nonexact pieces are needed for generated titles and suffixes; avoid matching abbreviations in other words.
    return pattern.sub(lambda match: FA[match.group()],s) if len(s)>4 else s

def shape_label(s):
    # Matplotlib 3.11 introduced native complex-text/BiDi layout. Passing a
    # pre-reordered string to it reverses the letters again.
    if Version(matplotlib.__version__) >= Version('3.11'):
        return s
    return '\n'.join(get_display(arabic_reshaper.reshape(line)) if re.search(r'[\u0600-\u06ff]',line) else line for line in s.split('\n'))

def localize_figure(fig):
    fig.canvas.draw()
    for ax in fig.axes:
        for axis_name in ('x', 'y'):
            get_labels=getattr(ax, f'get_{axis_name}ticklabels')
            get_ticks=getattr(ax, f'get_{axis_name}ticks')
            set_ticks=getattr(ax, f'set_{axis_name}ticks')
            labels=[label.get_text() for label in get_labels()]
            positions=get_ticks()
            translated=[translate_label(label) for label in labels]
            if len(labels)==len(positions) and translated!=labels:
                set_ticks(positions, labels=[shape_label(label) for label in translated])
    for t in fig.findobj(match=Text):
        if getattr(t,'_fa_localized',False): continue
        before=t.get_text();after=translate_label(before)
        if after!=before:
            t.set_text(shape_label(after));t.set_fontfamily('DejaVu Sans');t._fa_localized=True
    return fig

def enable_persian_charts():
    if getattr(plt.show, '_fa_wrapper', False):
        return
    original_show=plt.show
    def persian_show(*args,**kwargs):
        for number in plt.get_fignums():localize_figure(plt.figure(number))
        return original_show(*args,**kwargs)
    persian_show._fa_wrapper = True
    plt.show=persian_show

def localize_plotly(fig):
    # Browser handles RTL shaping itself. Only chart presentation changes.
    fig.update_layout(title=translate_label(fig.layout.title.text),xaxis_title=translate_label(fig.layout.xaxis.title.text),yaxis_title=translate_label(fig.layout.yaxis.title.text))
    for trace in fig.data:
        if trace.x is not None: trace.x=[translate_label(v) for v in trace.x]
        if trace.y is not None: trace.y=[translate_label(v) for v in trace.y]
        if trace.colorbar.title.text: trace.colorbar.title.text=translate_label(trace.colorbar.title.text)
        if trace.hovertemplate: trace.hovertemplate='%{y}<br>%{x}<br>میانه مساحت: %{customdata:,.0f} هکتار<extra></extra>'
    return fig
