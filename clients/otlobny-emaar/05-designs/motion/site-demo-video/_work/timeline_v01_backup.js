// THE ONLY FILE TO EDIT FOR RETIMING. One row per caption line = one voice-over segment.
// start/end in seconds. Everything else (scene cuts, scrolls, taps, word highlight, total length) follows from these numbers.
// text = on-screen caption; the spoken form of each line is in script_ar_v01.md.
window.LINES = [
  {id:1,  scene:'intro',       start: 0.60, end: 3.20, text:'صيانة ونظافة وتشغيل وضيافة وكوادر متخصصة،'},
  {id:2,  scene:'intro',       start: 3.35, end: 5.95, text:'كل ما تحتاجه منشأتك في مكان واحد.'},
  {id:3,  scene:'hero',        start: 6.70, end: 9.20, text:'تشغيل بلا تعقيد، وجاهزية بلا توقف،'},
  {id:4,  scene:'hero',        start: 9.35, end:11.75, text:'مع فريق يهتم بالنتيجة واستمرارية الخدمة.'},
  {id:5,  scene:'maintenance', start:12.50, end:15.30, text:'صيانة وقائية وتصحيحية ترفع جاهزية منشأتك،'},
  {id:6,  scene:'maintenance', start:15.45, end:17.05, text:'وتقلل توقف الأعمال.'},
  {id:7,  scene:'cleaning',    start:17.85, end:20.45, text:'نظافة وضيافة بفرق مدرّبة وخطط دورية،'},
  {id:8,  scene:'cleaning',    start:20.60, end:23.50, text:'وإشراف مستمر، وعمل يظهر في أدق التفاصيل.'},
  {id:9,  scene:'contracting', start:24.25, end:26.45, text:'مقاولات من الدراسة إلى التنفيذ،'},
  {id:10, scene:'contracting', start:26.60, end:28.60, text:'بنطاق واضح وتنفيذ منظم.'},
  {id:11, scene:'workforce',   start:29.35, end:31.85, text:'كوادر مؤهلة للتشغيل والضيافة والخدمات،'},
  {id:12, scene:'workforce',   start:32.00, end:33.50, text:'وفق متطلبات العمل.'},
  {id:13, scene:'more',        start:34.25, end:37.35, text:'زراعة وتشجير، وخدمات لوجستية، وتشغيل وصيانة الفنادق.'},
  {id:14, scene:'end',         start:38.05, end:40.75, text:'اختر الخدمة الأقرب لاحتياجك، واطلب عرض سعر،'},
  {id:15, scene:'end',         start:40.90, end:42.60, text:'عبر موقعنا otlobny.net'}
];
window.LEAD = 0.55;   // a scene starts this long before its first line
window.TAIL = 1.60;   // hold after the last line
window.HEADS = {
  intro:       ['كل ما تحتاجه منشأتك','في مكان واحد'],
  hero:        ['شريكك','في الجاهزية'],
  maintenance: ['صيانة تحافظ على','كفاءة مرافقك'],
  cleaning:    ['نظافة وضيافة','منظمة للمنشآت'],
  contracting: ['ترميم وإنشاء','وكهرباء وميكانيكا'],
  workforce:   ['كوادر تناسب','احتياج منشأتك'],
  more:        ['حلول متكاملة','لمنشآت أكثر كفاءة'],
  end:         ['اطلب عرض سعر']
};
