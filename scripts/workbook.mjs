import fs from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('..', import.meta.url));
const require = process.env.THRIFTKART_NODE_MODULES
  ? createRequire(path.join(process.env.THRIFTKART_NODE_MODULES, 'package.json'))
  : createRequire(import.meta.url);
const { Workbook, SpreadsheetFile } = await import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
const tables = JSON.parse(execFileSync(process.env.THRIFTKART_PYTHON || 'python3',
  ['-B', path.join(root, 'scripts/workbook_data.py')], { encoding: 'utf8' }));
const wb = Workbook.create();
const names = ['Summary','Inputs','Capacity','PERT','WBS','CPM','Resources','Gantt','Budget',
  'Schedule inputs','Daily allocation','Assumptions','Traceability','Risks'];
const widths = {
  Summary:[38,20,19,52], Inputs:[34,12,12,12,17,14], Capacity:[32,12,28,28],
  PERT:[35,10,10,10,14,14,15,12,14,14], WBS:[8,38,18,19,12,35,58],
  CPM:[8,18,8,8,8,8,8,8,12,13,13,34], Resources:[8,14,14,14,14,14,14,20],
  Gantt:[9,39,12,12,...Array(11).fill(7)], Budget:[31,15,62],
  'Schedule inputs':[9,13,16,14,14,14,14], 'Daily allocation':[10,12,15,15,15,15],
  Assumptions:[9,20,61,54], Traceability:[16,20,28,11,34,47],
  Risks:[9,22,15,6,6,8,8,55,43,45,47,12,25],
};
const titles = [
  'ThriftKart estimation and schedule','Case Study 72 supplied estimates','Team capacity and exam blackout',
  'Three-point expected effort','Work breakdown structure','Dependency and resource schedule',
  'Weekly resource allocation','Resource-feasible Gantt','Proposed grant allocation',
  'Staffing and leveled start inputs','Staffed hours by calendar weekday',
  'Assumptions and decisions register','Requirements and test traceability','Probability–impact risk register',
];
const col = index => String.fromCharCode('B'.charCodeAt(0)+index);
const sheets = Object.fromEntries(names.map(n => [n,wb.worksheets.add(n)]));
const rowAt = (name,id) => tables[name].findIndex(row => row[0]===id)+5;

for (const [i,name] of names.entries()) {
  const rows=tables[name], sheet=sheets[name];
  const width=rows[0].length, end=col(width-1);
  sheet.showGridLines=false;
  sheet.getRange('A1:A3').format.columnWidth=2.83203125;
  sheet.getRange('A2').values=[['x']];
  sheet.getRange('A2').format.font={name:'Helvetica Neue',size:9,color:'#92A7B0'};
  sheet.getRange('B2').values=[[titles[i]]];
  sheet.getRange('B3').values=[[name]];
  sheet.getRange(`B2:${end}2`).format.borders={bottom:{style:'thin',color:'#8AAFB9'}};
  sheet.getRange('B2').format.font={name:'Helvetica Neue',size:14,bold:true,color:'#233B50'};
  sheet.getRange('B3').format.font={name:'Helvetica Neue',size:10,color:'#496171'};
  const body=sheet.getRangeByIndexes(4,1,rows.length,width);
  body.values=rows;
  body.format.font={name:'Helvetica Neue',size:10,color:'#233B50'};
  body.format.wrapText=true;
  body.format.verticalAlignment='center';
  body.format.rowHeight=16;
  const header=sheet.getRange(`B5:${end}5`);
  header.format={fill:'#233B50',font:{name:'Helvetica Neue',size:10,bold:true,color:'#FFFFFF'},
    horizontalAlignment:'center',verticalAlignment:'center',wrapText:true,rowHeight:29};
  widths[name].forEach((w,index)=>sheet.getRange(`${col(index)}2:${col(index)}${rows.length+4}`).format.columnWidth=w);
  for (let j=1;j<rows.length;j++) {
    const row=sheet.getRange(`B${j+5}:${end}${j+5}`);
    if (j%2===0) row.format.fill='#F1F6F7';
    const lines=Math.max(...rows[j].map((v,k)=>typeof v==='string' ? Math.ceil(v.length/(widths[name][k]*1.03)) : 1));
    row.format.rowHeight=Math.max(16,lines*14+4);
  }
  if (name!=='Summary') sheet.freezePanes.freezeRows(5);
}
const cell=(s,a)=>sheets[s].getRange(a);
const f=(s,a,formula)=>{cell(s,a).formulas=[[formula]];};
const tint=(s,a)=>{cell(s,a).format.fill='#FFF3D8';};
tint('Inputs','C6:F10');
tint('Schedule inputs','C6:H20');
tint('Risks','E6:F16');
tint('Budget','C6:C9');
cell('Inputs','C6:E10').dataValidation={rule:{type:'whole',operator:'between',formula1:0,formula2:1000}};
cell('Inputs','F6:F10').dataValidation={rule:{type:'list',values:['Retained','Deferred']}};
cell('Risks','E6:F16').dataValidation={rule:{type:'whole',operator:'between',formula1:1,formula2:5}};
cell('Schedule inputs','E6:H20').dataValidation={rule:{type:'decimal',operator:'between',formula1:0,formula2:3}};
f('Capacity','C10','=C6*C7*C8');
f('Capacity','C11','=C10/C9');

for (let r=6;r<=10;r++) {
  for (const c of ['B','C','D','E']) f('PERT',c+r,`=Inputs!${c}${r}`);
  f('PERT','F'+r,`=C${r}+4*D${r}+E${r}`);
  f('PERT','G'+r,`=F${r}/6`);
  f('PERT','H'+r,`=G${r}*Capacity!$C$9`);
  f('PERT','I'+r,`=(E${r}-C${r})/6`);
  f('PERT','J'+r,`=I${r}^2`);
  f('PERT','K'+r,`=Inputs!F${r}`);
}
cell('PERT','G6:J10').setNumberFormat('0.0000');
cell('PERT','H6:H10').setNumberFormat('0');
for (let r=6;r<=20;r++) {
  f('WBS','E'+r,`='Schedule inputs'!D${r}`);
  f('WBS','F'+r,`=E${r}*SUM('Schedule inputs'!E${r}:H${r})`);
  const id=tables.CPM[r-5][0];
  const preds=tables.CPM[r-5][1].split(' ').filter(x=>x!=='—');
  const children=tables.CPM.slice(1).filter(item=>item[1].split(' ').includes(id));
  f('CPM','D'+r,`=WBS!E${r}`);
  f('CPM','E'+r,preds.length ? `=MAX(${preds.map(key=>'F'+rowAt('CPM',key)).join(',')})` : '=0');
  f('CPM','F'+r,`=E${r}+D${r}`);
  f('CPM','G'+r,`=H${r}-D${r}`);
  f('CPM','H'+r,children.length ? `=MIN(${children.map(item=>'G'+rowAt('CPM',item[0])).join(',')})` : `=F${r}`);
  f('CPM','I'+r,`=G${r}-E${r}`);
  f('CPM','J'+r,`=IF(I${r}=0,"Yes","No")`);
  f('CPM','K'+r,`='Schedule inputs'!C${r}`);
  f('CPM','L'+r,`=K${r}+D${r}`);
  f('Gantt','D'+r,`=CPM!K${r}`);
  f('Gantt','E'+r,`=CPM!L${r}`);
}
cell('WBS','F6:F20').setNumberFormat('0.00');
cell('Schedule inputs','E6:H20').setNumberFormat('0.0000');
for(let r=6;r<=16;r++){
  const week=r-5;
  const start=6+(week-1)*5, finish=start+4;
  for (const [i,c] of ['C','D','E','F'].entries()) {
    const dayColumn=['D','E','F','G'][i];
    f('Resources',c+r,`=SUM('Daily allocation'!${dayColumn}${start}:${dayColumn}${finish})`);
  }
  f('Resources','G'+r,`=SUM(C${r}:F${r})`);
  f('Resources','H'+r,`=IF(AND(B${r}>=Capacity!$C$12,B${r}<=Capacity!$C$13),Capacity!$C$14,Capacity!$C$10)`);
  f('Resources','I'+r,`=IF(H${r}=0,"Exam blackout","Normal")`);
}
cell('Resources','C6:G16').setNumberFormat('0.00');
for(let r=6;r<=60;r++){
  const prod=`((B${r}-1-IF(B${r}>Capacity!$C$13,Capacity!$C$13-Capacity!$C$12+1,0))*Capacity!$C$8+C${r}-1)`;
  const exam=`AND(B${r}>=Capacity!$C$12,B${r}<=Capacity!$C$13)`;
  for(let i=0;i<4;i++) {
    const target=['D','E','F','G'][i]+r;
    const source=['E','F','G','H'][i];
    f('Daily allocation',target,`=IF(${exam},0,SUMIFS('Schedule inputs'!${source}$6:${source}$20,CPM!$K$6:$K$20,"<="&${prod},CPM!$L$6:$L$20,">"&${prod}))`);
  }
}
cell('Daily allocation','D6:G60').setNumberFormat('0.0000');
for(let r=6;r<=20;r++) {
  for(let w=1;w<=11;w++) {
    const target=col(w+3)+r;
    if(w===9 || w===10){
      cell('Gantt',target).format.fill='#F4E8DC';
      continue;
    }
    const week=w>10?w-2:w;
    const lo=(week-1)*5,hi=week*5;
    f('Gantt',target,`=IF($D${r}=$E${r},IF(AND($E${r}>${lo},$E${r}<=${hi}),"◆",""),IF(AND($D${r}<${hi},$E${r}>${lo}),"■",""))`);
  }
}
cell('Gantt','F6:P20').format.horizontalAlignment='center';
cell('Gantt','F6:P20').conditionalFormats.addCustom('F6="■"',{fill:'#B8DCCC',font:{color:'#176657'}});
cell('Gantt','F6:P20').conditionalFormats.addCustom('F6="◆"',{fill:'#D9E6F3',font:{color:'#233B50',bold:true}});
cell('Gantt','B22').values=[['■  Planned work']];
cell('Gantt','D22').values=[['◆ Milestone']];
cell('Gantt','F22').values=[['× Exam blackout (Weeks 9–10)']];
f('Budget','C10','=SUM(C6:C9)');
f('Budget','C12','=C11-C10');
cell('Budget','C6:C12').setNumberFormat('"₹"#,##0');
for(let r=6;r<=16;r++){
  f('Risks','G'+r,`=E${r}*F${r}`);
  f('Risks','H'+r,`=1+COUNTIF($G$6:$G$16,">"&G${r})+COUNTIFS($G$6:$G$16,G${r},$F$6:$F$16,">"&F${r})+COUNTIFS($G$6:$G$16,G${r},$F$6:$F$16,F${r},$B$6:$B$16,"<"&B${r})`);
}
const sum = {
  C6:'=SUM(PERT!G6:G10)',C7:'=SUM(PERT!H6:H10)',C8:'=C7/Capacity!C10',
  C9:'=SUMIF(PERT!K6:K10,"Retained",PERT!H6:H10)',C10:`=WBS!F${rowAt('WBS','T07')}`,
  C11:`=WBS!F${rowAt('WBS','T06')}`,C12:`=WBS!F${rowAt('WBS','T08')}`,C13:'=SUM(C9:C12)',
  C14:`=SUM(${['T01','T02','T03','T10','T11'].map(k=>'WBS!F'+rowAt('WBS',k)).join(',')})`,
  C15:'=SUM(WBS!F6:F20)',C16:'=C15/Capacity!C9',C17:'=CPM!F20',C18:'=CPM!L20',
  C19:'="Week "&(INT((C18-1)/5)+1+IF(C18>40,2,0))&", Day "&(MOD(C18-1,5)+1)',
  C20:'=Budget!C10',C21:'=Budget!C12',
};
for(const [addr,formula] of Object.entries(sum)) f('Summary',addr,formula);
cell('Summary','C6:C8').setNumberFormat('0.00');
cell('Summary','C20:C21').setNumberFormat('"₹"#,##0');
wb.recalculate();
const allocationTotal=cell('Resources','G6:G16').values.flat().reduce((a,b)=>a+b,0);
if(Math.abs(allocationTotal-174)>1e-8) throw Error('Daily and weekly allocations did not reconcile: '+allocationTotal);
const expected=[24.5,147,2.45,86,12,12,15,125,49,174,29,28,31,'Week 7, Day 1',25000,125000];
const values=cell('Summary','C6:C21').values.flat();
if(!values.every((value,i)=>typeof value==='number' ? Math.abs(value-expected[i])<1e-8 : value===expected[i])) {
  throw Error(JSON.stringify({expected,values}));
}
const original=cell('Inputs','C6').values[0][0];
cell('Inputs','C6').values=[[original+6]];
wb.recalculate();
if(cell('Summary','C7').values[0][0]!==153) throw Error('Changed PERT input did not propagate');
cell('Inputs','C6').values=[[original]];
wb.recalculate();

const outfile=path.join(root,'04_Estimation_and_Schedule.xlsx');
const xlsx=await SpreadsheetFile.exportXlsx(wb);
await xlsx.save(outfile);
await fs.rm(outfile+'.inspect.ndjson',{force:true});
if(process.env.THRIFTKART_PREVIEW_DIR){
  const folder=process.env.THRIFTKART_PREVIEW_DIR;
  await fs.mkdir(folder,{recursive:true});
  for(const name of names){
    const end=col(tables[name][0].length-1);
    const preview=await wb.render({sheetName:name,range:`A1:${end}${Math.min(22,tables[name].length+4)}`,scale:1,format:'png'});
    await fs.writeFile(path.join(folder,`${name}.png`),new Uint8Array(await preview.arrayBuffer()));
  }
}
console.log(JSON.stringify({verified_summary:values,changed_input_hours:153,preview_sheets:names},null,2));
