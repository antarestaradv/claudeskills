/*
 * docx_helpers.js — Antarestar Host SOP house style.
 * Usage:
 *   const H = require("./docx_helpers");
 *   const c = [];
 *   c.push(...H.cover("SOP MAKE UP HOST LIVESTREAMING","Panduan ...","Versi 1.0  •  Host Live Antarestar"));
 *   c.push(H.pageBreak(), H.h1("1. Tujuan"), H.p("..."), H.bullet("..."));
 *   H.save(H.buildDoc(c, {title:"SOP Make Up Host", headerRight:"SOP Make Up Host Livestreaming", version:"1.0"}), "out.docx");
 * Requires: npm install -g docx
 */
const fs = require("fs");
const D = require("docx");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
  Header, Footer, AlignmentType, LevelFormat, TabStopType,
  HeadingLevel, BorderStyle, WidthType, ShadingType, VerticalAlign, PageNumber, PageBreak
} = D;

// ---- brand tokens ----
const T = { ORANGE:"E8622A", DARK:"1F2A37", SLATE:"475569", LIGHT:"F4F6F8", LINE:"D9DEE4",
            TEAL:"0E9A8C", RED:"C0392B", DOFILL:"EAF6F4", DONTFILL:"FBECEA", NOTEFILL:"FDEEE7" };

// ---- zone color codes (reuse across SOPs) ----
const ZONE_MAKEUP = { base:"0E9A8C", alis:"8B5A2B", mata:"7B4FB5", pipi:"E85D9B", hidung:"E8893B", bibir:"C0392B" };
const ZONE_OUTFIT = { outer:"16607A", vest:"E8622A", inner:"475569", bottom:"8B5A2B", acc:"7B4FB5" };

const noBorder = { top:{style:BorderStyle.NONE}, bottom:{style:BorderStyle.NONE}, left:{style:BorderStyle.NONE}, right:{style:BorderStyle.NONE} };

// ---- numbering: independent reset per list (use ref "n1".."n30") ----
function numConfig(){
  const cfg = [
    { reference:"bullets", levels:[{level:0,format:LevelFormat.BULLET,text:"\u2022",alignment:AlignmentType.LEFT,
      style:{run:{color:T.ORANGE},paragraph:{indent:{left:460,hanging:260}}}}] },
    { reference:"bullets2", levels:[{level:0,format:LevelFormat.BULLET,text:"\u2013",alignment:AlignmentType.LEFT,
      style:{run:{color:T.SLATE},paragraph:{indent:{left:760,hanging:260}}}}] },
  ];
  for (let i=1;i<=30;i++) cfg.push({ reference:"n"+i, levels:[{level:0,format:LevelFormat.DECIMAL,text:"%1.",
    alignment:AlignmentType.LEFT, style:{run:{bold:true,color:T.DARK},paragraph:{indent:{left:460,hanging:300}}}}]});
  return cfg;
}

// ---- text helpers ----
const SP = s => new TextRun({ text:s });
const lbl = (t,c=T.DARK) => new TextRun({ text:t, bold:true, color:c });
const h1 = t => new Paragraph({ heading:HeadingLevel.HEADING_1, children:[new TextRun(t)] });
const h2 = t => new Paragraph({ heading:HeadingLevel.HEADING_2, children:[new TextRun(t)] });
const h3 = t => new Paragraph({ heading:HeadingLevel.HEADING_3, children:[new TextRun(t)] });
const p = (r,o={}) => new Paragraph({ children:Array.isArray(r)?r:[new TextRun(r)], spacing:{after:120,line:276}, ...o });
const bullet = (t,ref="bullets") => new Paragraph({ numbering:{reference:ref,level:0}, spacing:{after:60,line:264}, children:Array.isArray(t)?t:[new TextRun(t)] });
const num = (t,ref) => new Paragraph({ numbering:{reference:ref,level:0}, spacing:{after:70,line:268}, children:Array.isArray(t)?t:[new TextRun(t)] });
const pageBreak = () => new Paragraph({ children:[new PageBreak()] });

// ---- zone header: white-on-color chip + bold title ----
function zoneHeader(chip, title, color){
  return new Paragraph({ spacing:{before:180,after:80}, children:[
    new TextRun({ text:"  "+chip+"  ", bold:true, color:"FFFFFF", size:24, shading:{type:ShadingType.CLEAR, fill:color} }),
    new TextRun({ text:"  "+title, bold:true, color:T.DARK, size:26 }),
  ]});
}

// ---- note box: colored left border, light fill ----
function noteBox(title, lines, fill=T.LIGHT, accent=T.ORANGE){
  const kids = [ new Paragraph({ spacing:{after:60}, children:[new TextRun({text:title, bold:true, color:accent, size:22})] }) ];
  lines.forEach(l => kids.push(new Paragraph({ spacing:{after:40}, children:Array.isArray(l)?l:[new TextRun({text:l, size:21, color:T.DARK})] })));
  return new Table({ width:{size:9360,type:WidthType.DXA}, columnWidths:[9360],
    rows:[ new TableRow({ children:[ new TableCell({ width:{size:9360,type:WidthType.DXA}, shading:{type:ShadingType.CLEAR, fill},
      borders:{ left:{style:BorderStyle.SINGLE,size:24,color:accent}, top:{style:BorderStyle.SINGLE,size:2,color:fill}, bottom:{style:BorderStyle.SINGLE,size:2,color:fill}, right:{style:BorderStyle.SINGLE,size:2,color:fill} },
      margins:{top:120,bottom:120,left:200,right:160}, children:kids }) ] }) ] });
}

// ---- table cell ----
function cell(content,{fill,bold,color,w,head=false,align}={}){
  const runs = (Array.isArray(content)?content:[content]).map(t => typeof t==="string"
    ? new TextRun({ text:t, bold:bold||head, color:color||(head?"FFFFFF":T.DARK), size:21 }) : t);
  return new TableCell({ width:{size:w,type:WidthType.DXA}, shading:fill?{type:ShadingType.CLEAR,fill}:undefined,
    verticalAlign:VerticalAlign.CENTER, margins:{top:70,bottom:70,left:120,right:120},
    borders:{ top:{style:BorderStyle.SINGLE,size:1,color:T.LINE}, bottom:{style:BorderStyle.SINGLE,size:1,color:T.LINE}, left:{style:BorderStyle.SINGLE,size:1,color:T.LINE}, right:{style:BorderStyle.SINGLE,size:1,color:T.LINE} },
    children:[ new Paragraph({ alignment:align||AlignmentType.LEFT, children:runs }) ] });
}

// ---- simple table from rows (row 0 = header) ----
function table(rows, colWidths){
  return new Table({ width:{size:colWidths.reduce((a,b)=>a+b,0),type:WidthType.DXA}, columnWidths:colWidths,
    rows: rows.map((r,i)=> new TableRow({ tableHeader:i===0, children: r.map((c,j)=>
      cell(c,{ w:colWidths[j], head:i===0, fill:i===0?T.DARK:(j===0?T.LIGHT:undefined), bold:i!==0&&j===0 }) ) })) });
}

// ---- do/don't table ----
function dosDonts(pairs){
  return new Table({ width:{size:9360,type:WidthType.DXA}, columnWidths:[4680,4680], rows:[
    new TableRow({ tableHeader:true, children:[
      cell("\u2713  DO (Lakukan)",{w:4680,fill:T.TEAL,head:true,align:AlignmentType.CENTER}),
      cell("\u2717  DON\u2019T (Hindari)",{w:4680,fill:T.RED,head:true,align:AlignmentType.CENTER}) ]}),
    ...pairs.map(r=> new TableRow({ children:[ cell(r[0],{w:4680,fill:T.DOFILL}), cell(r[1],{w:4680,fill:T.DONTFILL}) ]})) ]});
}

// ---- checklist ----
function checklist(items){
  return items.map(c => new Paragraph({ spacing:{after:70}, children:[
    new TextRun({ text:"\u2610  ", size:26, color:T.ORANGE }), new TextRun({ text:c, size:22, color:T.DARK }) ]}));
}

// ---- image ----
const imgRun = (file,w,h,ext="png") => new ImageRun({ type:ext, data:fs.readFileSync(file), transformation:{width:w,height:h} });
function imageCentered(file,w,h,ext,caption){
  const out=[ new Paragraph({ alignment:AlignmentType.CENTER, spacing:{before:60,after:caption?40:120}, children:[imgRun(file,w,h,ext)] }) ];
  if (caption) out.push(new Paragraph({ alignment:AlignmentType.CENTER, spacing:{after:120}, children:[new TextRun({text:caption, italics:true, size:18, color:T.SLATE})] }));
  return out;
}

// ---- cover (returns array of paragraphs; follow with pageBreak()) ----
function cover(title, subtitle, versionLine, intro=[]){
  const out = [
    new Paragraph({ spacing:{before:1600}, alignment:AlignmentType.CENTER, children:[new TextRun({text:"ANTARESTAR", bold:true, size:30, color:T.ORANGE, characterSpacing:60})] }),
    new Paragraph({ alignment:AlignmentType.CENTER, spacing:{after:40}, children:[new TextRun({text:"STANDARD OPERATING PROCEDURE", bold:true, size:20, color:T.SLATE, characterSpacing:120})] }),
    new Paragraph({ alignment:AlignmentType.CENTER, spacing:{before:200,after:200}, border:{bottom:{style:BorderStyle.SINGLE,size:6,color:T.ORANGE,space:14},top:{style:BorderStyle.SINGLE,size:6,color:T.ORANGE,space:14}}, children:[new TextRun({text:title, bold:true, size:46, color:T.DARK})] }),
    new Paragraph({ alignment:AlignmentType.CENTER, spacing:{after:60}, children:[new TextRun({text:subtitle, italics:true, size:23, color:T.SLATE})] }),
  ];
  intro.forEach((line,i)=> out.push(new Paragraph({ alignment:AlignmentType.CENTER, spacing:i===0?{before:600}:{}, children:[new TextRun({text:line, size:20, color:T.SLATE})] })));
  out.push(new Paragraph({ alignment:AlignmentType.CENTER, spacing:{before:900}, children:[new TextRun({text:versionLine, size:20, color:T.DARK})] }));
  return out;
}

// ---- document skeleton ----
function buildDoc(children, { title="SOP Antarestar", headerRight=title, version="1.0" }={}){
  return new Document({
    creator:"Antarestar", title,
    styles:{ default:{ document:{ run:{font:"Arial",size:22,color:T.DARK} } }, paragraphStyles:[
      { id:"Heading1", name:"Heading 1", basedOn:"Normal", next:"Normal", quickFormat:true, run:{size:30,bold:true,color:T.DARK,font:"Arial"}, paragraph:{spacing:{before:280,after:140},outlineLevel:0,border:{bottom:{style:BorderStyle.SINGLE,size:14,color:T.ORANGE,space:6}}} },
      { id:"Heading2", name:"Heading 2", basedOn:"Normal", next:"Normal", quickFormat:true, run:{size:26,bold:true,color:T.ORANGE,font:"Arial"}, paragraph:{spacing:{before:200,after:100},outlineLevel:1} },
      { id:"Heading3", name:"Heading 3", basedOn:"Normal", next:"Normal", quickFormat:true, run:{size:23,bold:true,color:T.SLATE,font:"Arial"}, paragraph:{spacing:{before:160,after:80},outlineLevel:2} },
    ]},
    numbering:{ config:numConfig() },
    sections:[{
      properties:{ page:{ size:{width:12240,height:15840}, margin:{top:1300,right:1440,bottom:1300,left:1440} } },
      headers:{ default:new Header({ children:[ new Paragraph({ tabStops:[{type:TabStopType.RIGHT,position:9360}], border:{bottom:{style:BorderStyle.SINGLE,size:4,color:T.LINE,space:4}}, children:[
        new TextRun({text:"ANTARESTAR", bold:true, size:16, color:T.ORANGE}), new TextRun({text:"\t"+headerRight, size:16, color:T.SLATE}) ] }) ] }) },
      footers:{ default:new Footer({ children:[ new Paragraph({ alignment:AlignmentType.CENTER, children:[
        new TextRun({text:"Halaman ", size:16, color:T.SLATE}), new TextRun({children:[PageNumber.CURRENT], size:16, color:T.SLATE}),
        new TextRun({text:"  \u2022  Versi "+version+"  \u2022  Internal Antarestar", size:16, color:T.SLATE}) ] }) ] }) },
      children,
    }]
  });
}

function save(doc, path){ return Packer.toBuffer(doc).then(buf=>{ fs.writeFileSync(path, buf); console.log("OK", path, buf.length); return path; }); }

module.exports = { D, T, ZONE_MAKEUP, ZONE_OUTFIT, noBorder, numConfig,
  SP, lbl, h1, h2, h3, p, bullet, num, pageBreak, zoneHeader, noteBox, cell, table, dosDonts, checklist,
  imgRun, imageCentered, cover, buildDoc, save };
