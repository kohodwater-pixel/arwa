// THE ONLY FILE TO EDIT FOR RETIMING. One row per caption line = one voice-over segment.
// start/end in seconds. Everything else (scene cuts, scrolls, taps, word highlight, total length) follows from these numbers.
// text = on-screen caption; the spoken form of each line is in script_ar_v01.md.
window.LINES = [
  {id:1,  scene:'intro',       start: 0.60, end: 5.04, text:'صيانة ونظافة وتشغيل وضيافة وكوادر متخصصة،'},
  {id:2,  scene:'intro',       start: 5.17, end: 8.38, text:'كل ما تحتاجه منشأتك في مكان واحد.'},
  {id:3,  scene:'hero',        start: 9.28, end: 13.35, text:'تشغيل بلا تعقيد، وجاهزية بلا توقف،'},
  {id:4,  scene:'hero',        start: 13.45, end: 16.91, text:'مع فريق يهتم بالنتيجة واستمرارية الخدمة.'},
  {id:5,  scene:'maintenance', start: 17.80, end: 22.58, text:'صيانة وقائية وتصحيحية ترفع جاهزية منشأتك،'},
  {id:6,  scene:'maintenance', start: 22.68, end: 24.73, text:'وتقلل توقف الأعمال.'},
  {id:7,  scene:'cleaning',    start: 25.63, end: 29.85, text:'نظافة وضيافة بفرق مدرّبة وخطط دورية،'},
  {id:8,  scene:'cleaning',    start: 30.00, end: 34.44, text:'وإشراف مستمر، وعمل يظهر في أدق التفاصيل.'},
  {id:9,  scene:'contracting', start: 35.34, end: 38.01, text:'مقاولات من الدراسة إلى التنفيذ،'},
  {id:10, scene:'contracting', start: 38.16, end: 41.27, text:'بنطاق واضح وتنفيذ منظم.'},
  {id:11, scene:'workforce',   start: 42.16, end: 45.98, text:'كوادر مؤهلة للتشغيل والضيافة والخدمات،'},
  {id:12, scene:'workforce',   start: 46.13, end: 47.98, text:'وفق متطلبات العمل.'},
  {id:13, scene:'more',        start: 48.88, end: 54.66, text:'زراعة وتشجير، وخدمات لوجستية، وتشغيل وصيانة الفنادق.'},
  {id:14, scene:'end',         start: 55.55, end: 59.16, text:'اختر الخدمة الأقرب لاحتياجك، واطلب عرض سعر،'},
  {id:15, scene:'end',         start: 59.23, end: 61.75, text:'عبر موقعنا otlobny.net'}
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
