/* ===== SAFETY STRIP =====
   The first block on a drug page: six conditions, each answered with a clause
   taken verbatim from that drug's own label and the number of the section it
   came from. A condition the label never mentions says so. No letter grades,
   no safe/unsafe verdict, no colour code borrowed from anywhere else. */
var SF_K={pregnancy:"الحمل",lactation:"الرضاعة",g6pd:"نقص G6PD",htn:"الضغط",dm:"السكر",asthma:"الربو"};
var SF_TAG={contra:"في الموانع",boxed:"في التحذير المبرز",warn:"في التحذيرات",section:"قسم في النشرة",indication:"مؤشر استخدام",none:"غير مذكور"};
var SF_WHERE={contra:"الموانع",boxed:"التحذير المبرز",warn:"التحذيرات",section:"الفئات الخاصة",indication:"المؤشرات",none:""};
function SafetyStrip(props){
  var data=SF_DATA[props.g];
  var st=(0,K.useState)(null);
  var open=st[0],setOpen=st[1];
  if(!data||data.r!==props.route)return null;
  var rows=[];
  for(var i=0;i<data.c.length;i++){
    var cell=data.c[i];
    var isOpen=open===i;
    var none=cell.s==="none";
    rows.push((0,c.jsxs)("div",{className:"sf-row sf-row-"+cell.s+(isOpen?" sf-row-open":""),children:[
      (0,c.jsxs)("button",{type:"button",className:"sf-rowbtn",onClick:(function(idx){return function(){setOpen(open===idx?null:idx);};})(i),"aria-expanded":isOpen,children:[
        (0,c.jsxs)("span",{className:"sf-main",children:[
          (0,c.jsx)("span",{className:"sf-k",children:SF_K[cell.k]}),
          (0,c.jsx)("span",{className:"sf-tag",children:SF_TAG[cell.s]})]}),
        (0,c.jsx)("span",{className:"sf-sec",children:cell.sec||""}),
        none?null:(0,c.jsx)("span",{className:"sf-q",dir:"ltr",children:cell.q})
      ]}),
      isOpen?(0,c.jsxs)("div",{className:"sf-open",children:[
        none?null:(0,c.jsx)("p",{className:"sf-quote",dir:"ltr",children:cell.q}),
        cell.more?(0,c.jsx)("p",{className:"sf-quote",dir:"ltr",children:cell.more}):null,
        none?null:(0,c.jsxs)("p",{className:"sf-from",children:[
          (0,c.jsx)("span",{children:"القسم"}),
          (0,c.jsx)("span",{className:"sf-num",children:cell.sec}),
          (0,c.jsx)("span",{children:"·"}),
          (0,c.jsx)("span",{children:SF_WHERE[cell.s]||""}),
          (0,c.jsx)("span",{children:"·"}),
          (0,c.jsx)("span",{children:"من نص النشرة حرفيًا"})]}),
        cell.der?(0,c.jsx)("p",{className:"sf-der",children:"الخانة دي متجمّعة من التحذيرات، مش من قسم مخصص للحالة."}):null,
        none?(0,c.jsx)("p",{className:"sf-der",children:"دوّرنا في الموانع والتحذيرات والفئات الخاصة وقسمي الحمل والرضاعة. مفيش ذكر للحالة دي في النشرة، والتطبيق مش بيحط حكم من عنده."}):null
      ]}):null
    ]},cell.k));
  }
  return (0,c.jsxs)("section",{className:"sf",children:[
    (0,c.jsx)("p",{className:"sf-kicker",children:"قبل الجرعة"}),
    (0,c.jsx)("h3",{className:"sf-title",children:"الأمان في نظرة"}),
    (0,c.jsx)("p",{className:"sf-note",children:"ست خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم، واللي النشرة ما بتتكلمش عنه مكتوب «غير مذكور»."}),
    (0,c.jsx)("div",{className:"sf-rows",children:rows}),
    (0,c.jsxs)("div",{className:"sf-foot",children:[
      (0,c.jsxs)("p",{className:"sf-foot-l",children:[
        (0,c.jsx)("span",{children:"المصدر: نشرة FDA للدوا ده"}),
        (0,c.jsx)("b",{dir:"ltr",children:data.dt})]}),
      (0,c.jsx)("p",{className:"sf-foot-l",children:"أرقام الخانات هي أقسام النشرة نفسها، وتقدر تفتح النشرة كاملة من كارت المصدر تحت."})
    ]})
  ]});
}
