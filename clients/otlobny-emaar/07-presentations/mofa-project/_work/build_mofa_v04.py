"""Build otlobny-emaar_project-proposal_mofa_ar_v04.html (780 x 540 pt pages).

Content comes from the client's Fakeeh deck (_originals/client-uploads_2026-12-14/),
re-ordered and corrected per brief_mofa-project_2026-12-14.md. Every change to the
old wording is listed in ../build-notes_v01.md.

Run: python3 build_mofa_v01.py   (writes ../otlobny-emaar_project-proposal_mofa_ar_v04.html)
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'otlobny-emaar_project-proposal_mofa_ar_v04.html')

COMPANY = 'شركة اطلبني اعمار للصيانة والنظافة'
MINISTRY = 'وزارة الخارجية'
PROJECT = 'مشروع صيانة ونظافة مبنى فرع وزارة الخارجية بالمدينة المنورة'

e = html.escape

# ---------------------------------------------------------------- content
GOALS = [
    'إنجاز الأعمال المطلوبة في الوقت المحدد حسب البلاغات.',
    'إنجاز أعمال المشروع بأعلى جودة ممكنة.',
    'تلبية المتطلبات من المشروع.',
    'التنبؤ بالأعطال قبل حدوثها عن طريق الصيانة الوقائية.',
    'الحفاظ على استمرارية نظام العمل.',
    'الجاهزية للتعامل مع جميع بلاغات الصيانة خلال 24 ساعة عن طريق فريق الطوارئ.',
]

STAFF = [  # (role, count)
    ('مشرف موقع', 1),
    ('مقدّم ضيافة (ويتر)', 2),
    ('فني صيانة', 1),
    ('عامل نظافة', 4),
    ('عاملة نظافة', 2),
]
STAFF_TOTAL = sum(c for _, c in STAFF)
assert STAFF_TOTAL == 10

FLOORS = ['الدور الأول', 'الدور الثاني', 'الدور الثالث', 'الدور الرابع',
          'الدور الخامس', 'الدور السادس', 'السطح']

# Scope cells in the old deck's reading order (row by row, right cell first).
CLEANING = [
    'أعمال النظافة لكافة المناطق من ساحات ومبانٍ وورش ومستودعات، والتخلص من النفايات والمواد التالفة ونقلها للمواقع المحددة لها من قبل الجهات ذات العلاقة خارج حدود المبنى.',
    'غسيل أحواض المراحيض وبالوعات التصريف والأرضيات والحوائط بواسطة مواد مناسبة والحفاظ عليها في جو معقم وجاف طوال اليوم، وتوفير أوراق المراحيض وأوراق التنشيف والصابون، وكنس وجرف كل المناطق المحيطة بكل المبنى.',
    'أعمال النظافة الداخلية اليومية للمباني وما تشمله من مكاتب وممرات ودورات مياه وسلالم ومصاعد، وتنظيف الزجاج والأثاث وفتحات التكييف وخلافه، واستعمال المنظفات والمطهرات ومنعشات الجو.',
    'تنظيف خزانات غرف مكيفات الهواء داخل المبنى، وتنظيف النوافذ والزجاج والستائر من الداخل والخارج وكل ما يعلق بها.',
    'تنظيف وكنس ومسح الأرضيات والبلاط والحوائط والغرف والهياكل الخشبية من البقع والأوساخ العالقة بواسطة منظفات خاصة وتجفيفها.',
    'تجميع النفايات من جميع المكاتب، وتنظيف فتحات مكيفات الهواء، وتنظيف ومسح المكاتب والطاولات والكراسي وخزانات الكتب وقطع الأثاث الأخرى وتلميعها.',
    'تقديم جميع الخدمات الخاصة لتجميع مياه المجاري والتخلص منها.',
    'تنظيف مصابيح الإضاءة بالأساليب والمواد المعتمدة لذلك.',
    'تفريغ حاويات المهملات وتنظيفها، ثم جمع الأوساخ وبقايا الأوراق في أكياس بلاستيكية ونقلها لمكان مخصص.',
    'التخلص من جميع النفايات والفضلات الصلبة وتجميعها ونقلها للمناطق المخصصة لطرح النفايات.',
]

HOSPITALITY = [  # agency wording, to be confirmed by the client
    'تقديم الضيافة للموظفين والزوار.',
    'تجهيز قاعات الاجتماعات وخدمتها.',
    'المحافظة على نظافة وترتيب أركان الضيافة.',
]

CIVIL_1 = [
    'الصيانة الوقائية والإصلاح لجميع المباني والمستودعات والورش وكافة المرافق، وإصلاح ومعالجة الأسطح الخرسانية والبلاطات التالفة والمهترئة للأسطح وأطراف البلاطات وبلوكات التغطية والبلاطات المجاورة، وتكسير الخرسانات القديمة ووضع خرسانات جديدة حسب المواصفات الفنية ومن ثم معالجتها كيميائياً لتكون مقاومة لعوامل الرطوبة والأملاح.',
    'صيانة مواقف السيارات والأسوار الأمنية الجديدة وغرف التحكم الجديدة والبوابات الرئيسية والفرعية الجديدة، ويشتمل هذا العمل على صيانة الأعمال الخرسانية الموجودة بالمواقف ومن ثم إجراء الدهانات اللازمة لها بصفة دورية، كما يتضمن العمل صيانة الأسوار والبوابات المتخللة لها وذلك باستبدال الأجزاء التالفة وإعادة تركيب أجزاء جديدة، كما يتم عمل أي إصلاحات تتطلبها البوابات ودهانها.',
    'إصلاح جميع مناطق الخرسانات التالفة في جميع مناطق المبنى والمناطق التابعة له التي تظهر بها شقوق أو كسور، كما يتم صيانة أعمال تمديدات المياه والصرف الصحي داخل وخارج المباني، وعمل ترميمات لأعمال السيراميك والدهانات الداخلية والخارجية بصفة دورية.',
    'صيانة أسطح المباني وذلك باستخدام المواد العازلة اللازمة لحماية أسقف المباني من الأضرار الناتجة عن تسرب المياه من الأسقف ومن ثم تآكل الخرسانة وصدأ حديد التسليح.',
    'إجراء الصيانة الدورية والوقائية لشبكات المياه العذبة والري وصرف المياه السطحية وتصريف ومعالجة مياه المجاري، ويشتمل هذا العمل على صيانة الخطوط الرئيسية والفرعية للشبكات وتبديل المحابس التالفة.',
    'صيانة جميع أنواع النجارة والألومنيوم بما في ذلك الأبواب والنوافذ والطاولات والكراسي.',
]
CIVIL_2 = [
    'صيانة وتخطيط الطرق والساحات ووضع العلامات الإرشادية وصيانتها وعمل أي لوحات جديدة عند الحاجة، بالإضافة إلى ترميم الطرق الإسفلتية وإصلاح الشروخ المتواجدة بها وذلك بتعبئة الشروخ بمادة إسفلتية بعد نظافتها جيداً وإزالة الأتربة الموجودة بها.',
    'إصلاحات غرف التفتيش التي تتطلب أعمالاً خرسانية لجسم الغرفة، وعمل الأغطية اللازمة بدلاً من الأغطية التالفة، كما يتم عمل صيانة دورية لغرف صرف الأمطار والصرف الصحي وذلك بصيانة الغرف الخاصة بها ونظافتها من الرمال والأتربة أولاً بأول، كما يشتمل العمل على صيانة شبكة مياه المجاري وخزانات المعالجة والمضخات الخاصة بها وأيضاً مضخات المياه العذبة، وعمل الإصلاحات اللازمة لها أولاً بأول ودون الإضرار بالعمل.',
    'صيانة وترميم وتنظيف وكشط الدهانات القديمة وتجهيز الأسطح للطلاء ومعالجتها بالدهانات الأولية المقاومة للصدأ، وبعد ذلك بالدهان الخارجي.',
    'صيانة خزانات مياه الشرب الأرضية والعلوية للمباني والمحافظة عليها نظيفة بصفة مستمرة، ومعالجة وإصلاح جميع التشققات التي قد تنشأ في الجدران والأرضيات والأسطح فور حدوثها بمواد مناسبة وآمنة.',
    'نقل وتنظيم وترحيل أثاث المكاتب والمعدات والفواصل المركبة بين المكاتب (حسب الطلب).',
    'صيانة شاملة لجميع المضخات والصمامات والضواغط ونفاخات الهواء في شبكات المياه العذبة والصرف الصحي ومكافحة الحريق، وطلاؤها بطبقة مقاومة للأملاح والتآكل بواسطة جهة متخصصة.',
]

ELECTRICAL = [
    'صيانة المرافق والأنظمة الكهربائية والمنافع وإبقاؤها في حالة تشغيلية جيدة على مدار الساعة، وأيضاً شبكة الكابلات الرئيسية والفرعية بالموقع، وإعادة لف المواتير الكهربائية بجميع أنواعها وأحجامها المتوفرة.',
    'إجراء الصيانة الوقائية الدورية لكافة التجهيزات الكهربائية بالمحطات الفرعية والرئيسية وما تحتويه من محولات وقواطع ومرحلات وغيرها، والمحافظة عليها بحالة تشغيلية ممتازة بحيث يضمن استمرار تدفق التيار الكهربائي لكافة المناطق بصفة آمنة وعلى مدار الساعة.',
    'إجراء الصيانة والإصلاح لكافة تركيبات الإضاءة الداخلية والخارجية بكافة المناطق، والتي تشتمل على الإنارة الداخلية للمباني والخارجية داخل نطاق العقد.',
    'صيانة وإصلاح المعدات في محطة الطاقة الرئيسية والمحطات الفرعية مثل قواطع الدائرة الهوائية والمحولات وقضبان التوصيلات ومرحلات الوقاية، وأيضاً صيانة وإصلاح المحركات وأجهزة التحكم في المحركات لكافة المعدات.',
    'إجراء كافة أنواع الصيانة اللازمة لكافة تجهيزات المحطة الرئيسية والمحطات الفرعية طبقاً لتعليمات الشركة المصنعة وطبقاً للمواصفات القياسية السعودية والدولية.',
    'صيانة الخدمات الفنية الابتدائية لمجموعات مفاتيح الكهرباء ومرحلات الحماية ومحولات خفض الفولتية داخل محطات الكهرباء الفرعية، وتوفير ما تطلبه الأقسام والإدارات الأخرى من خدمات في أعمال الكهرباء.',
]
ELECTRICAL_WIDE = 'تشغيل المولد الاحتياطي مرة واحدة أسبوعياً على الحمل لمدة ساعة واحدة وفحصه أثناء فترة التشغيل، وجاهزيته للعمل في أي وقت ولأي فترة زمنية في حالة انقطاع التيار الكهربائي من شركة الكهرباء السعودية.'

ELECTRONIC = [
    'صيانة وإصلاح وتشغيل السنترال وكافة التجهيزات التابعة له، وشبكة كوابل الهاتف الداخلية والخارجية التي تندرج تحت المسؤولية، وكافة أجهزة الهاتف بالموقع.',
    'إزالة الأتربة من داخل وخارج الكابل وأجهزة المآمير، وكذلك فحص التوصيلات الداخلية والخارجية والكشف على البطاريات وفحص الماء المقطر ونسبة الأسيد، وكذلك التعرف على الأعطال في الخطوط الداخلية والخارجية والعمل على إصلاحها بصفة يومية.',
    'الكشف العام وفحص أجهزة التغذية بالطاقة، وأيضاً الكشف على البرمجة العامة للسنترال.',
    'صيانة جهاز تسجيل المكالمات وفقاً لتوصيات الشركة المصنعة وإعداد البرمجة المطلوبة.',
]

PEST = [
    'تنفيذ أعمال مكافحة الآفات والحشرات والقوارض في المنشأة والمناطق على مدار الساعة.',
    'استخدام وسائل ومعدات حديثة مع مراعاة عدم استخدام المواد السامة ذات التأثير على الإنسان أو الحيوان أو المأكولات.',
]

IRRIGATION = [
    'ري الأشجار يومياً تبعاً لحالة الطقس بما يضمن المحافظة على نضارتها.',
    'تأمين وتوفير الأشجار والنباتات والزهور والبذور والحشائش وكافة مستلزمات الزراعة.',
    'القيام بالتشذيب والتقليم والتسميد بصفة دورية، والحفاظ على مناطق الحشائش الخضراء مهذبة في كافة الأوقات.',
    'ري وتسميد الحدائق ونباتات الزينة في كافة الأوقات للحفاظ على المظهر الجيد، والقيام بتنظيف المناطق حول الأشجار بصفة دورية.',
    'الحفاظ على شكل ومستوى الحلقات الخرسانية حول الأشجار والمناطق الخضراء ودهانها.',
    'إبدال النباتات والزهور الموسمية في الأوقات الصحيحة، وتوفير المياه الصالحة لري المزروعات.',
    'الحرص على أن تكون الرشاشات كافية وفي حالة تشغيلية ممتازة، واستبدال الرشاشات التالفة.',
    'وضع تربة حدائق إضافية في المناطق الخضراء التي تقل فيها هذه التربة، لنشر حشائش خضراء جديدة في المناطق المتأثرة.',
]

PLAN_PROJECT = [
    'يتم تحديد نطاق المشروع ومواقع العمل به، وعمل تقسيم جغرافي لفريق العمل بالمشروع بحيث يكون كل فريق عمل مسؤولاً عن موقعه.',
    'يتم عمل إسقاطات لكافة مواقع العمل بالمبنى المشمول بالعقد، ورفعها للمشرف على العقد (الجهة المالكة للعقد) للاعتماد أو الرفض والإيضاح للمقاول بالتعديلات اللازمة، والعمل على تغييرها وفقاً للمعايير والمتطلبات واعتمادها من الجهة المعنية.',
]
PLAN_HR = [
    'إعداد هيكل تنظيمي للمشروع مفصل مع توضيح مهام وصلاحيات العمل لكل كادر المشروع، ويتم توزيع فريق العمل طبقاً لخطة إدارة نطاق العمل، ويتم تحديد ساعات العمل لكل كادر حسب المهام الموكلة إليه.',
    'يقوم مشرف الموقع بالمتابعة الإدارية ومتابعة تحرك الكوادر البشرية لتلبية مهام عملهم، للمحافظة على الجداول الزمنية وخطط إدارة الوقت والجودة.',
    'عمل خطة طوارئ في حالة وجود أي عجز لظروف قهرية خارجة عن الإرادة، وتجهيز حلول بديلة ليتم المحافظة على الخطط الزمنية لجداول الأعمال.',
]
PLAN_RISK = [
    'يتم عمل خطة لإدارة كافة المخاطر المتوقع حدوثها بالمشروع، وعمل إجراءات محددة يتم اتخاذها للعمل على المحافظة على سير العمل بنطاق المشروع طبقاً للجدول الزمني والجودة المطلوبة.',
    'يتم اعتمادها من قبل الجهة المالكة المشرفة على العقد، أو الإيضاح بالتعديلات اللازمة والعمل على تغييرها وفقاً للمعايير والمتطلبات، واعتمادها من الجهات المعنية والإشعار.',
]
PLAN_EMERGENCY = [
    'تجهيز فرقة طوارئ في حالة حدوث أي أعطال على مدار 24 ساعة، ويتم التواصل مع مشرف الموقع عن طريق وسائل التواصل للإبلاغ عن أي أعطال طارئة وعلى الفور.',
    'يتم التعامل مع الأعطال من قبل فني الصيانة المختص باحترافية عالية.',
]
MEETING_INTRO = 'عمل اجتماعات أسبوعية يحضرها:'
MEETING_ROLES = ['مدير المشروع من الجهة المالكة.', 'مشرف الموقع.', 'ممثل الشركة.']
MEETING_PURPOSE = 'وذلك لمناقشة الأعمال المنجزة والاطلاع على التقارير وتحليلها، واستعراض المشاكل إن وجدت وإيجاد حلول لها.'

TRANSPORT = [
    ('icon-bus.png', 'يتم نقل الكادر يومياً من السكن إلى موقع العمل وتوزيعهم حسب نطاق عملهم.'),
    ('icon-car.png', 'سيارة خاصة مجهزة بورشة ومعدات للتعامل مع البلاغات الطارئة.'),
]

BACK_TEXT = 'صيانة ونظافة مبنى فرع وزارة الخارجية بالمدينة المنورة'
UNIFORMS = [
    ('عمال النظافة', 'يتكون الزي من قطعتين', 'uniform_cleaner-male_front_logo.png', 'uniform_cleaner-male_back.png'),
    ('عاملات النظافة', 'يتكون الزي من قطعتين', 'photo_uniform-female-cleaner_front_logo.png', None),  # v04: client image, front only; badge on wearer's LEFT
    ('فني الصيانة', 'يتكون الزي من قطعة واحدة', 'uniform_technician_front_logo.png', 'uniform_technician_back.png'),
]

# Contact details: exactly as brand-context.md section 1 (email confirmed 2026-11-28)
CONTACT = [
    ('الهاتف / واتساب', '+966 54 955 5514'),
    ('البريد الإلكتروني', 'info@otlobny.co'),
    ('الموقع الإلكتروني', 'otlobny.net'),
]

# ---------------------------------------------------------------- css
CSS = r"""
@font-face{font-family:'Tajawal';font-weight:400;src:url('assets/fonts/Tajawal-Regular.ttf') format('truetype')}
@font-face{font-family:'Tajawal';font-weight:500;src:url('assets/fonts/Tajawal-Medium.ttf') format('truetype')}
@font-face{font-family:'Tajawal';font-weight:700;src:url('assets/fonts/Tajawal-Bold.ttf') format('truetype')}
@font-face{font-family:'Tajawal';font-weight:800;src:url('assets/fonts/Tajawal-ExtraBold.ttf') format('truetype')}
:root{--navy:#1F3162;--royal:#3758B0;--green:#5AC584;--tint:#F7F8FC;--rule:#C9D0E0;--muted:#56607E}
@page{size:780pt 540pt;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#d9dce4}
body{font-family:'Tajawal',sans-serif;color:var(--navy);direction:rtl;letter-spacing:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:780pt;height:540pt;position:relative;overflow:hidden;background:#fff url('assets/img/bg-pattern.jpg') center/cover no-repeat;page-break-after:always;break-after:page}
@media screen{.page{margin:0 auto 18pt;box-shadow:0 2px 10px rgba(0,0,0,.25)}}
.page:last-child{page-break-after:auto;break-after:auto}

/* master: header */
.hdr-band{position:absolute;top:0;right:0;width:420pt;height:84pt;background:var(--navy);border-bottom-left-radius:64pt}
.hdr-title{position:absolute;top:0;right:40pt;height:84pt;display:flex;align-items:center;color:#fff;font-weight:700;font-size:26pt;line-height:1.2}
.hdr-logos{position:absolute;top:13pt;left:36pt;height:60pt;display:flex;direction:ltr;align-items:center}
.slot{height:52pt;width:auto;padding:0 4pt;display:flex;align-items:center;justify-content:center}.slot img{height:52pt;width:auto;display:block}
.cover-band .slot{height:104pt;padding:0}.cover-band .slot img{height:104pt}
.hdr-div{width:0.75pt;height:44pt;background:var(--rule);margin:0 18pt}
.lockup-hdr{width:130pt;height:auto;display:block}
/* master: footer */
.ftr-bar{position:absolute;left:0;right:0;bottom:0;height:7pt;background:var(--green)}
.ftr-proj{position:absolute;right:40pt;bottom:15pt;font-size:9.5pt;font-weight:500;color:var(--muted);line-height:1.2}
.pno{position:absolute;left:40pt;bottom:13pt;min-width:20pt;height:20pt;border-radius:10pt;background:var(--navy);color:#fff;font-size:10pt;font-weight:700;display:flex;align-items:center;justify-content:center;padding:2pt 6pt 0}
/* master: content area */
.content{position:absolute;top:104pt;right:40pt;left:40pt;bottom:46pt;overflow:hidden}

/* section bar */
.sec{height:34pt;border-radius:10pt;background:var(--green);color:var(--navy);font-weight:700;font-size:18pt;display:flex;align-items:center;justify-content:center;margin-bottom:12pt;line-height:1}
.sec small{font-size:12pt;font-weight:500;margin-right:8pt}
/* two-column scope grid */
.gbox{border:1.2pt solid var(--navy);border-radius:14pt;background:rgba(255,255,255,.92);display:grid;grid-template-columns:1fr 1fr;overflow:hidden}
.cell{position:relative;padding:9pt 28pt 9pt 16pt;font-size:10.5pt;line-height:1.65;border-bottom:.75pt solid var(--rule)}
.cell:nth-child(odd){border-left:.75pt solid var(--rule)}
.cell.wide{grid-column:1/-1;border-left:none}
.cell.last{border-bottom:none}
.cell::before{content:'';position:absolute;right:13pt;top:15pt;width:6pt;height:6pt;border-radius:50%;background:var(--green)}
.gbox.lg .cell{font-size:12pt;padding:14pt 30pt 14pt 18pt}
.gbox.lg .cell::before{top:21pt}

/* cover */
.cover{background:var(--navy)}
.cover-photo{position:absolute;left:0;top:0;width:300pt;height:540pt;object-fit:cover;object-position:50% 40%}
.cover-stripe{position:absolute;left:300pt;top:0;width:7pt;height:540pt;background:var(--green)}
.cover-co{position:absolute;top:34pt;right:40pt;color:#fff;font-size:14pt;font-weight:500;line-height:1.4}
.cover-chev{position:absolute;top:36pt;left:337pt;width:150pt;height:auto}
.cover-title{position:absolute;top:96pt;right:40pt;width:413pt;border:1.5pt solid #fff;border-radius:34pt;padding:20pt 26pt 18pt;color:#fff;text-align:center;font-weight:700;font-size:28pt;line-height:1.45}
.badge{position:absolute;top:276pt;right:40pt;width:413pt;height:90pt;border:1.5pt solid rgba(255,255,255,.85);border-radius:24pt;display:flex;align-items:center;color:#fff;padding:0 26pt}
.badge .lbl{font-size:17pt;font-weight:700;padding-left:22pt;border-left:1pt solid rgba(255,255,255,.5);line-height:1.5}
.badge .num{font-size:56pt;font-weight:800;line-height:1;margin:0 22pt 0 10pt;padding-top:8pt}
.badge .unit{display:flex;flex-direction:column;line-height:1.35}
.badge .unit b{font-size:21pt;font-weight:700}
.badge .unit span{font-size:15pt;font-weight:500;color:var(--green)}
.cover-band{position:absolute;left:307pt;right:0;bottom:0;height:140pt;background:#fff;border-top-left-radius:56pt;display:flex;direction:ltr;align-items:center;padding:0 40pt 0 56pt;justify-content:space-between}
.cover-band .lockup{width:190pt;height:auto;display:block}

/* building page */
.bld{display:flex;gap:40pt;height:100%}
.bld-text{flex:1}
.bld-photo{width:300pt;height:370pt;margin-top:10pt;position:relative;flex:none}
.bld-photo::before{content:'';position:absolute;left:-40pt;right:30pt;top:-10pt;height:10pt;background:var(--green)}
.bld-photo::after{content:'';position:absolute;left:-40pt;right:30pt;bottom:-10pt;height:10pt;background:var(--green)}
.bld-photo img{width:100%;height:100%;object-fit:cover;border-radius:14pt;display:block}
.bld-lead{background:var(--green);border-radius:12pt;padding:9pt 18pt 7pt;font-size:17pt;font-weight:700;line-height:1.5;margin-bottom:18pt}
.floors{display:flex;flex-direction:column;gap:8pt}
.floor{display:flex;align-items:center;height:36pt;width:290pt;border:1.4pt solid var(--navy);border-radius:18pt;background:#fff;font-size:16pt;font-weight:700;line-height:1}
.floor .n{width:36pt;height:36pt;margin:-1.4pt -1.4pt -1.4pt 0;border-radius:50%;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;font-size:16pt;padding-top:3pt;flex:none}
.floor .t{padding:3pt 16pt 0}
.floor.roof .n{background:var(--green);color:var(--navy)}
.floor.roof{border-color:var(--green);border-width:2pt}

/* goals */
.goals{display:flex;gap:30pt;height:100%;align-items:center}
.goal-icon{width:190pt;height:190pt;border-radius:50%;background:var(--navy);display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 0 7pt var(--green)}
.goal-icon img{width:62%}
.goal-grid{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:12pt}
.gcard{display:flex;align-items:center;gap:12pt;background:#fff;border:1pt solid var(--rule);border-radius:14pt;padding:12pt 14pt;min-height:84pt}
.gnum{width:30pt;height:30pt;border-radius:50%;background:var(--green);color:var(--navy);font-weight:800;font-size:14pt;display:flex;align-items:center;justify-content:center;padding-top:3pt;flex:none}
.gtext{font-size:13pt;line-height:1.6;font-weight:500}
.sub-title{display:inline-flex;align-items:center;height:42pt;padding:2pt 26pt 0;border-radius:14pt;background:var(--green);color:var(--navy);font-weight:700;font-size:21pt;line-height:1}

/* staff */
.staff{display:flex;gap:46pt;align-items:center;height:100%;padding:0 20pt}
.stbl{flex:1;border-collapse:separate;border-spacing:0;border:1.2pt solid var(--navy);border-radius:14pt;overflow:hidden;background:#fff}
.stbl th{background:var(--navy);color:#fff;font-weight:700;font-size:15pt;height:40pt;padding:4pt 18pt 0}
.stbl td{font-size:15pt;font-weight:500;height:42pt;padding:4pt 18pt 0;border-top:.75pt solid var(--rule)}
.stbl .c-no{width:54pt;text-align:center;color:var(--muted)}
.stbl .c-role{text-align:right}
.stbl .c-cnt{width:110pt;text-align:center;font-weight:700}
.stbl th.c-no{color:#fff}
.stbl th+th,.stbl td+td{border-right:.75pt solid var(--rule)}
.stbl tr.total td{background:var(--green);font-weight:800;color:var(--navy);border-top:none}
.stat{width:210pt;height:210pt;border-radius:50%;background:var(--navy);box-shadow:0 0 0 8pt var(--green);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;flex:none}
.stat b{font-size:84pt;font-weight:800;line-height:1}
.stat span{font-size:16pt;font-weight:500;line-height:1.4;margin-top:6pt}

/* org chart */
.org{position:relative;height:100%}
.org svg{position:absolute;inset:0;width:100%;height:100%}
.onode{position:absolute;display:flex;align-items:center;height:36pt;border-radius:18pt;background:var(--navy);color:#fff;font-weight:700;font-size:15pt;line-height:1;padding:3pt 16pt 0 8pt;transform:translateX(50%)}
.onode .c{width:26pt;height:26pt;border-radius:50%;background:var(--green);color:var(--navy);font-weight:800;display:flex;align-items:center;justify-content:center;font-size:14pt;margin-right:10pt;padding-top:2pt;order:2}
.onode.top{height:46pt;border-radius:23pt;font-size:20pt;background:var(--green);color:var(--navy)}
.onode.top .c{background:var(--navy);color:#fff;width:32pt;height:32pt}
.ogroup{position:absolute;transform:translateX(50%);font-weight:700;font-size:15pt;color:var(--navy);background:#fff;border:1.4pt solid var(--green);border-radius:12pt;height:32pt;padding:3pt 20pt 0;display:flex;align-items:center;line-height:1}
.org-total{position:absolute;bottom:0;left:0;right:0;text-align:center;font-size:13pt;font-weight:700}
.org-total span{display:inline-block;background:#fff;border:1pt solid var(--rule);border-radius:12pt;padding:7pt 18pt 4pt}

/* hospitality */
.hwrap{height:calc(100% - 46pt);display:flex;align-items:center}.hcards{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:18pt}.hcards.two{grid-template-columns:1fr 1fr}
.hcard{background:#fff;border:1.2pt solid var(--navy);border-radius:18pt;padding:24pt 20pt 20pt;text-align:center;min-height:200pt;justify-content:center;display:flex;flex-direction:column;align-items:center;gap:16pt}
.hcard .gnum{width:44pt;height:44pt;font-size:20pt}
.hcard p{font-size:16pt;font-weight:500;line-height:1.6}
.hcard p,.gtext,.bld-lead,.tcol p,.cover-title{text-wrap:balance}
.cell,.tbox li,.tbox p,.ubul li{text-wrap:pretty}

/* plans */
.plan{display:flex;gap:40pt;height:100%;align-items:center}
.plan-text{flex:1}
.tbox{margin-top:16pt;border:1.2pt solid var(--navy);border-radius:18pt;background:rgba(255,255,255,.94);padding:16pt 22pt}
.tbox ul{list-style:none}
.tbox li{position:relative;padding-right:20pt;font-size:13.5pt;line-height:1.75;margin-bottom:10pt}
.tbox li:last-child{margin-bottom:0}
.tbox li::before{content:'';position:absolute;right:2pt;top:9pt;width:7pt;height:7pt;border-radius:50%;background:var(--green)}
.tbox p{font-size:13.5pt;line-height:1.75}
.tbox p+ul{margin:8pt 0 10pt}
.tbox ul.roles li{font-weight:700;margin-bottom:4pt}
.plan-vis{width:300pt;height:330pt;position:relative;flex:none}
.triad svg{position:absolute;inset:0}
.circ{position:absolute;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}
.circ.big{width:150pt;height:150pt;left:75pt;top:0;border:6pt solid var(--green)}
.circ.sm{width:112pt;height:112pt;top:205pt;border:4.5pt solid #1d1d1f}
.circ.sm.l{left:0}.circ.sm.r{left:188pt}
.circ img{width:66%;height:66%;object-fit:contain}
.circ.big img{width:70%;height:70%}
.solo{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.solo .navyc{width:230pt;height:230pt;border-radius:50%;background:var(--navy);box-shadow:0 0 0 8pt var(--green);display:flex;align-items:center;justify-content:center}
.solo .navyc img{width:66%}
.solo img.free{height:300pt;width:auto}

/* transport */
.trans{display:grid;grid-template-columns:1fr 1fr;gap:40pt;padding:4pt 30pt 0}
.tcol{display:flex;flex-direction:column;align-items:center;text-align:center;gap:20pt}
.tcol img{width:190pt;height:190pt}
.tcol p{font-size:16pt;font-weight:500;line-height:1.65;max-width:300pt}
.chev-strip{position:absolute;left:0;right:0;bottom:4pt;height:24pt;width:100%;object-fit:fill;opacity:.95}

/* uniforms */
.uni{display:flex;gap:36pt;height:100%;align-items:center}
.uni-text{flex:1;padding-right:10pt}
.ubul{list-style:none;margin-top:16pt;display:flex;flex-direction:column;gap:9pt}
.ubul li{position:relative;background:var(--navy);color:#fff;border-radius:14pt;padding:8pt 36pt 6pt 18pt;font-size:12.5pt;font-weight:500;line-height:1.6}
.ubul li::before{content:'';position:absolute;right:-6pt;top:50%;margin-top:-9pt;width:18pt;height:18pt;border-radius:50%;background:var(--green);box-shadow:0 0 0 2.5pt #fff}
.ubul li b{font-weight:700}
.uni-imgs{width:330pt;flex:none}
.frames{display:flex;gap:12pt}
.frame{flex:1;background:#fff;border:1.5pt solid #d4d8e2;border-radius:12pt;height:318pt;padding:8pt;display:flex;align-items:center;justify-content:center}
.frame img{max-width:100%;max-height:100%;object-fit:contain;display:block}
.caps{display:flex;gap:12pt;margin-top:6pt}
.uni-imgs.one{width:330pt;display:flex;flex-direction:column;align-items:center}.uni-imgs.one .frames{width:250pt}.uni-imgs.one .frame{height:362pt;padding:6pt}.uni-imgs.one .caps{width:250pt}
.caps span{flex:1;text-align:center;font-size:10pt;font-weight:700;line-height:1.5}
.uni-note{margin-top:4pt;text-align:center;font-size:9.5pt;color:var(--muted);line-height:1.5}

/* closing */
.closing{background:var(--navy)}
.cl-wrap{position:absolute;inset:0 0 7pt 0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center}
.cl-wrap .lockup{width:270pt;height:auto;margin-bottom:26pt}
.cl-thanks{font-size:26pt;font-weight:700;line-height:1.4}
.cl-co{font-size:15pt;font-weight:500;line-height:1.6;margin-top:4pt;color:#DDE3F2}
.cl-contact{display:flex;gap:16pt;margin-top:30pt}
.cl-contact div{border:1pt solid rgba(255,255,255,.45);border-radius:14pt;padding:9pt 18pt 7pt;min-width:170pt}
.cl-contact span{display:block;font-size:10pt;color:var(--green);font-weight:700;line-height:1.5}
.cl-contact bdi{display:block;font-size:13pt;font-weight:500;direction:ltr;line-height:1.5}
.cl-chev{position:absolute;top:40pt;left:40pt;width:160pt}
"""

# ---------------------------------------------------------------- masters
LOCKUP_C = 'assets/img/otlobny-emaar_logo_lockup-colour_ar-en_v03.svg'
LOCKUP_R = 'assets/img/otlobny-emaar_logo_lockup-reversed_ar-en_v03.svg'
pages = []


def slot():
    # fixed 140 x 56 pt slot for the ministry logo; holds the name in type until the file arrives
    return f'<div class="slot" data-slot="ministry-logo"><img src="assets/img/logo_ministry-of-foreign-affairs.png" alt="{e(MINISTRY)}"></div>'


def interior(title, body, extra=''):
    n = len(pages) + 1
    pages.append(f'''
<section class="page" data-page="{n}">
  <div class="hdr-band"></div><h1 class="hdr-title">{e(title)}</h1>
  <div class="hdr-logos">{slot()}<div class="hdr-div"></div><img class="lockup-hdr" src="{LOCKUP_C}" alt="اطلبني — شركة اطلبني اعمار"></div>
  <div class="content">{body}</div>{extra}
  <div class="ftr-proj">{e(PROJECT)}</div><div class="pno">{n}</div><div class="ftr-bar"></div>
</section>''')


def grid(items, wide=None, lg=False):
    cells = []
    allc = list(items) + ([wide] if wide else [])
    for i, t in enumerate(items):
        last = (wide is None) and (i >= len(items) - (2 if len(items) % 2 == 0 else 1))
        cls = 'cell' + (' last' if last else '')
        if wide is None and len(items) % 2 == 1 and i == len(items) - 1:
            cls += ' wide'
        cells.append(f'<div class="{cls}">{e(t)}</div>')
    if wide:
        cells.append(f'<div class="cell wide last">{e(wide)}</div>')
    return f'<div class="gbox{" lg" if lg else ""}">{"".join(cells)}</div>'


def scope(title, items, wide=None, lg=False, part=None):
    sub = f'<small>({part})</small>' if part else ''
    interior('نبذة عن المشروع', f'<div class="sec">{e(title)}{sub}</div>{grid(items, wide, lg)}')


# ---------------------------------------------------------------- 1 cover
pages.append(f'''
<section class="page cover" data-page="1">
  <img class="cover-photo" src="assets/img/photo_mofa-building-facade.jpg" alt="مبنى وزارة الخارجية">
  <div class="cover-stripe"></div>
  <img class="cover-chev" src="assets/img/chevrons-navy-green.png" alt="">
  <div class="cover-co">{e(COMPANY)}</div>
  <h1 class="cover-title">مشروع صيانة ونظافة<br>مبنى فرع وزارة الخارجية<br>بالمدينة المنورة</h1>
  <div class="badge"><div class="lbl">مدة العقد</div><div class="num">3</div><div class="unit"><b>أشهر</b><span>قابلة للتمديد</span></div></div>
  <div class="cover-band">{slot()}<img class="lockup" src="{LOCKUP_C}" alt="اطلبني — شركة اطلبني اعمار"></div>
</section>''')

# ---------------------------------------------------------------- 2 building
floors = ''.join(
    f'<div class="floor{" roof" if f == "السطح" else ""}"><div class="n">{i + 1 if f != "السطح" else '<svg width="16" height="13" viewBox="0 0 16 13" aria-hidden="true"><path d="M8 0 L16 8 H13 V13 H3 V8 H0 Z" fill="#1F3162"/></svg>'}</div><div class="t">{e(f)}</div></div>'
    for i, f in enumerate(FLOORS))
interior('نطاق الأعمال', f'''<div class="bld">
  <div class="bld-text"><div class="bld-lead">مبنى فرع وزارة الخارجية بالمدينة المنورة<br>والمكوّن من 6 أدوار مع السطح</div><div class="floors">{floors}</div></div>
  <div class="bld-photo"><img src="assets/img/photo_mofa-building-facade.jpg" alt="مبنى وزارة الخارجية"></div>
</div>''')

# ---------------------------------------------------------------- 3 goals
gcards = ''.join(f'<div class="gcard"><div class="gnum">{i + 1}</div><div class="gtext">{e(g)}</div></div>' for i, g in enumerate(GOALS))
interior('الأهداف', f'<div class="goals"><div class="goal-grid">{gcards}</div><div class="goal-icon"><img src="assets/img/icon-goals.png" alt=""></div></div>')

# ---------------------------------------------------------------- 4 staff
rows = ''.join(f'<tr><td class="c-no">{i + 1}</td><td class="c-role">{e(r)}</td><td class="c-cnt">{c}</td></tr>' for i, (r, c) in enumerate(STAFF))
interior('كوادر المشروع', f'''<div class="staff">
  <table class="stbl"><thead><tr><th class="c-no">م</th><th class="c-role">الوظيفة</th><th class="c-cnt">العدد</th></tr></thead>
  <tbody>{rows}<tr class="total"><td class="c-no"></td><td class="c-role">الإجمالي</td><td class="c-cnt">{STAFF_TOTAL}</td></tr></tbody></table>
  <div class="stat"><b>{STAFF_TOTAL}</b><span>إجمالي كوادر المشروع</span></div>
</div>''')

# ---------------------------------------------------------------- 5 org chart
# content box is 700 x 390 pt. x measured from the LEFT edge (absolute 'right' used via transform)
def node(cls, label, count, x, y):
    # x = centre from the right edge of the content box
    return f'<div class="{cls}" style="right:{x}pt;top:{y}pt"><span>{e(label)}</span><span class="c">{count}</span></div>'


cols = [(140, 'النظافة', [('عامل نظافة', 4), ('عاملة نظافة', 2)]),
        (350, 'الضيافة', [('مقدّم ضيافة (ويتر)', 2)]),
        (560, 'الصيانة', [('فني صيانة', 1)])]
W = 700
parts = [f'<div class="onode top" style="right:{350}pt;top:8pt"><span>مشرف موقع</span><span class="c">1</span></div>']
lines = [f'<line x1="{W-350}" y1="54" x2="{W-350}" y2="96"/>', f'<line x1="{W-560}" y1="96" x2="{W-140}" y2="96"/>']
for x, g, roles in cols:
    lines.append(f'<line x1="{W-x}" y1="96" x2="{W-x}" y2="136"/>')
    parts.append(f'<div class="ogroup" style="right:{x}pt;top:136pt">{e(g)}</div>')
    y = 214
    lines.append(f'<line x1="{W-x}" y1="168" x2="{W-x}" y2="{y + 18 + (len(roles) - 1) * 60}"/>')
    for r, c in roles:
        parts.append(node('onode', r, c, x, y))
        y += 60
# translateX(50%) with 'right' positions the node centre on x (RTL-safe)
interior('الهيكل التنظيمي', f'''<div class="org">
  <svg viewBox="0 0 {W} 390" preserveAspectRatio="none"><g stroke="#1F3162" stroke-width="1.6" fill="none">{"".join(lines)}</g></svg>
  {"".join(parts)}
  <div class="org-total"><span>إجمالي كوادر المشروع: {STAFF_TOTAL}</span></div>
</div>''')

# ---------------------------------------------------------------- scope of services
scope('النظافة', CLEANING)
hc = ''.join(f'<div class="hcard"><div class="gnum">{i + 1}</div><p>{e(t)}</p></div>' for i, t in enumerate(HOSPITALITY))
interior('نبذة عن المشروع', f'<div class="sec">خدمات الضيافة</div><div class="hwrap"><div class="hcards">{hc}</div></div>')
scope('الصيانة المدنية', CIVIL_1, part='1 من 2')
scope('الصيانة المدنية', CIVIL_2, part='2 من 2')
scope('الصيانة الكهربائية', ELECTRICAL, wide=ELECTRICAL_WIDE)
scope('الصيانة الإلكترونية', ELECTRONIC, lg=True)
pc = ''.join(f'<div class="hcard"><div class="gnum">{i + 1}</div><p>{e(t)}</p></div>' for i, t in enumerate(PEST))
interiors_pest = interior('نبذة عن المشروع', f'<div class="sec">مكافحة الحشرات والقوارض</div><div class="hwrap"><div class="hcards two">{pc}</div></div>')
scope('ري جميع المزروعات والأشجار', IRRIGATION, lg=True)

# ---------------------------------------------------------------- plans
ICONS = {'bulb': 'icon-bulb.png', 'people': 'icon-people.png', 'warn': 'icon-warning.png'}


def triad(main, a, b):
    return f'''<div class="plan-vis triad">
  <svg viewBox="0 0 300 330"><g stroke="#1d1d1f" stroke-width="4"><line x1="150" y1="75" x2="56" y2="261"/><line x1="150" y1="75" x2="244" y2="261"/><line x1="56" y1="261" x2="244" y2="261"/></g></svg>
  <div class="circ big"><img src="assets/img/{ICONS[main]}" alt=""></div>
  <div class="circ sm l"><img src="assets/img/{ICONS[a]}" alt=""></div>
  <div class="circ sm r"><img src="assets/img/{ICONS[b]}" alt=""></div></div>'''


def plan(sub, items, vis, intro_html=''):
    lis = ''.join(f'<li>{e(t)}</li>' for t in items)
    body = f'<div class="plan"><div class="plan-text"><div class="sub-title">{e(sub)}</div><div class="tbox">{intro_html}<ul>{lis}</ul></div></div>{vis}</div>'
    interior('الخطط العامة للمشروع', body)


plan('خطة إدارة المشروع', PLAN_PROJECT, triad('bulb', 'warn', 'people'))
plan('خطة إدارة الموارد البشرية', PLAN_HR, triad('people', 'warn', 'bulb'))
plan('خطة إدارة المخاطر', PLAN_RISK, triad('warn', 'people', 'bulb'))
plan('خطة الطوارئ', PLAN_EMERGENCY, '<div class="plan-vis"><div class="solo"><img class="free" src="assets/img/icon-24h.png" alt=""></div></div>')
roles = ''.join(f'<li>{e(r)}</li>' for r in MEETING_ROLES)
interior('الخطط العامة للمشروع', f'''<div class="plan"><div class="plan-text"><div class="sub-title">الاجتماعات</div>
  <div class="tbox"><p>{e(MEETING_INTRO)}</p><ul class="roles">{roles}</ul><p>{e(MEETING_PURPOSE)}</p></div></div>
  <div class="plan-vis"><div class="solo"><div class="navyc"><img src="assets/img/icon-meetings.png" alt=""></div></div></div></div>''')

# ---------------------------------------------------------------- transport
tc = ''.join(f'<div class="tcol"><img src="assets/img/{i}" alt=""><p>{e(t)}</p></div>' for i, t in TRANSPORT)
interior('حركة السير', f'<div class="trans">{tc}</div>')

# ---------------------------------------------------------------- uniforms
for title, pieces, front, back in UNIFORMS:
    bl = [pieces, 'الألوان المعتمدة: حسب الموضح بالصورة',
          ('<b>من الأمام على اليسار:</b> شعار اطلبني' if back is None else '<b>من الأمام على اليمين:</b> شعار اطلبني'),
          ('<b>من الأمام على اليمين:</b> شعار وزارة الخارجية' if back is None else '<b>من الأمام على اليسار:</b> شعار وزارة الخارجية'),
          f'<b>من الخلف:</b> يتم كتابة اسم المشروع «{BACK_TEXT}»']
    lis = ''.join(f'<li>{t if "<b>" in t else e(t)}</li>' for t in bl)
    if back is None:
        imgs = f'<div class="uni-imgs one"><div class="frames"><div class="frame"><img src="assets/img/{front}" alt="الزي من الأمام"></div></div><div class="caps"><span>من الأمام</span></div></div>'
    else:
        imgs = f'<div class="uni-imgs"><div class="frames"><div class="frame"><img src="assets/img/{front}" alt="الزي من الأمام"></div><div class="frame"><img src="assets/img/{back}" alt="الزي من الخلف"></div></div><div class="caps"><span>من الأمام</span><span>من الخلف</span></div></div>'
    interior('نماذج الزي', f'''<div class="uni"><div class="uni-text"><div class="sub-title">{e(title)}</div><ul class="ubul">{lis}</ul></div>
  {imgs}</div>''')

# ---------------------------------------------------------------- closing
cc = ''.join(f'<div><span>{e(k)}</span><bdi>{e(v)}</bdi></div>' for k, v in CONTACT)
pages.append(f'''
<section class="page closing" data-page="{len(pages) + 1}">
  <img class="cl-chev" src="assets/img/chevrons-navy-green.png" alt="">
  <div class="cl-wrap"><img class="lockup" src="{LOCKUP_R}" alt="اطلبني — شركة اطلبني اعمار">
  <div class="cl-thanks">شكراً لكم</div><div class="cl-co">{e(COMPANY)}</div>
  <div class="cl-contact">{cc}</div></div>
  <div class="ftr-bar"></div>
</section>''')

doc = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>{e(PROJECT)} — {e(COMPANY)}</title>
<style>{CSS}</style></head>
<body>{"".join(pages)}
</body></html>'''
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(doc)
print('pages:', len(pages), '->', os.path.normpath(OUT))
