// Browser subset of the Python project schema. Keep all code generation pure.
((root)=>{
  const types=['REAL','INT','DINT','BOOL'];
  const directions=['INPUT','OUTPUT','INPUT_OUTPUT','STATIC','TEMP'];
  const sections=['VAR_INPUT','VAR_OUTPUT','VAR_IN_OUT','VAR','VAR_TEMP'];
  const allowedComparisons=['>','>=','<','<=','=','<>'];
  const limits={INT:[-32768,32767],DINT:[-2147483648,2147483647],REAL:[-3.4028234e38,3.4028234e38]};
  const reserved=new Set(('VAR VAR_INPUT VAR_OUTPUT VAR_TEMP VAR_IN_OUT END_VAR FUNCTION_BLOCK END_FUNCTION_BLOCK IF END_IF THEN ELSE ELSIF TRUE FALSE AND OR XOR NOT MOD BEGIN END FOR WHILE DO TO BY RETURN CASE OF END_CASE VERSION CONSTANT RETAIN STRUCT TYPE BOOL INT DINT REAL STRING TIME WORD BYTE DWORD LREAL FUNCTION DATA_BLOCK END_FUNCTION END_DATA_BLOCK SINT UINT UDINT USINT LINT ULINT LWORD CHAR WCHAR WSTRING DATE TOD DT S5TIME TIMER COUNTER ARRAY AT').split(' '));
  function check(ok,msg){ if(!ok)throw Error(msg); }
  function identifier(s) {
    return typeof s==='string' && /^[A-Za-z][A-Za-z0-9_]{0,62}$/.test(s) && !s.endsWith('_') && !s.includes('__') && !reserved.has(s.toUpperCase());
  }
  function plain(value,what){
    check(typeof value==='string' && value.trim() && value.length<=96 && !/[\x00-\x1f\u2028\u2029]/.test(value),what+'应为 1 至 96 个字符的单行文本');
    return value.trim();
  }
  function numeric(v,type,name){
    if(type==='BOOL'){
      check(['true','false'].includes(String(v).toLowerCase()),name+' 请填写 TRUE 或 FALSE');
      return String(v).toLowerCase()==='true';
    }
    const n=Number(v);
    check(/^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$/.test(String(v)) && Number.isFinite(n),name+' 需要有效数值');
    check(n>=limits[type][0] && n<=limits[type][1] && (type==='REAL'? n===0 || Math.fround(n)!==0 :Number.isInteger(n)),name+' 超出 '+type+' 的取值范围或类型不符');
    return n;
  }
  function scalar(v,type){
    if (type==='BOOL') return v?'TRUE':'FALSE';
    if (type==='REAL') return 'REAL#'+(Number.isInteger(v)&&Math.abs(v)<1e21?v.toFixed(1):String(v).replace('e','E'));
    return type+'#'+v;
  }
  function normalize(data){
    check(data && Array.isArray(data.parameters) && data.parameters.length>0 && data.parameters.length<=100,'请配置 1 到 100 个变量');
    const block=data.custom_properties?.block_name;
    check(identifier(block),'功能块名称无效，请用字母开头的英文标识符');
    const project_name=plain(data.project_name,'项目名');
    const names=new Set();
    const parameters=data.parameters.map((p,i)=>{
      const {name,data_type:type,param_type:dir}=p;
      const label='第 '+(i+1)+' 行';
      check(identifier(name),label+' 的变量名无效或为关键字');
      check(!names.has(name.toLowerCase()),'变量名重复（不区分大小写） '+name);
      names.add(name.toLowerCase());
      check(types.includes(type)&&directions.includes(dir),label+' 包含不支持的类型或方向');
      const present=p.default_value!=='' && p.default_value!=null;
      check(!present || !['TEMP','INPUT_OUTPUT'].includes(dir),name+' 的方向不支持初始值，请清空');
      const value=present?numeric(p.default_value,type,name):null;
      const description=p.description ? plain(p.description,'说明') : '';
      return {name,data_type:type,param_type:dir,default_value:value,description};
    });
    check(['AUTO','MANUAL','HYBRID'].includes(data.control_mode),'控制模式无效');
    const loop_time=Number(data.loop_time);
    check(Number.isFinite(loop_time)&&loop_time>0 && loop_time<=60,'扫描周期应大于 0 且不超过 60 秒');
    check(Array.isArray(data.alarms) && data.alarms.length<=20,'最多添加 20 条告警');
    const alarms=data.alarms.map((a,i)=>{
      const m=/^([A-Za-z][A-Za-z0-9_]*) (>=|<=|<>|=|>|<) (\S+)$/.exec(a.condition);
      const field=parameters.find(p=>p.name===m?.[1]);
      check(field && field.param_type==='INPUT','告警 '+(i+1)+' 需要有效的输入变量，请重新选择');
      check(field.data_type!=='BOOL'||['=','<>'].includes(m[2]),'布尔告警只支持 = 和 <>');
      const value=numeric(m[3],field.data_type,'告警 '+(i+1));
      const alarm_name=plain(a.alarm_name,'告警名');
      check(!names.has('alarm_'+(i+1)),'请保留自动变量名 Alarm_'+(i+1));
      return {alarm_id:i+1,alarm_name,condition:field.name+' '+m[2]+' '+String(value),level:'WARNING',message:alarm_name,enable:true};
    });
    return {project_name,control_mode:data.control_mode,loop_time,parameters,alarms,outputs:[],custom_properties:{block_name:block}};
  }
  const xml=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&apos;");
  const md=s=>String(s).replace(/[\\|*_`\[\]<>!#~]/g,'\\$&');
  function generate(raw){
    const data=normalize(raw);
    const {project_name:name,parameters,alarms,control_mode:mode,loop_time:cycle}=data;
    const block=data.custom_properties.block_name;
    const scl=['FUNCTION_BLOCK "'+block+'"','{ S7_Optimized_Access := \'TRUE\' }','VERSION : 0.1','   // '+name,'   // Interface draft. Review all outputs in TIA Portal.'];
    const note=['# '+md(name),'','功能块 '+md(block)+' · 模式 '+mode+' · 计划扫描周期 '+cycle+' s','','|变量|方向|类型|初始值|说明|','|---|---|---|---|---|'];
    const doc=['<?xml version="1.0" encoding="UTF-8"?>','<Project name="'+xml(name)+'" block="'+block+'" mode="'+mode+'" loopTime="'+cycle+'">'];
    directions.forEach((dir,i)=>{
      const fields=parameters.filter(p=>p.param_type===dir);
      if(!fields.length && !(dir==='OUTPUT'&&alarms.length))return;
      scl.push('   '+sections[i]);
      for(const p of fields){
        const val=p.default_value;
        scl.push('      '+p.name+' : '+p.data_type+(val===null?'':' := '+scalar(val,p.data_type))+';'+(p.description?' // '+p.description:''));
        note.push('|'+[p.name,dir,p.data_type,val??'—',p.description].map(md).join('|')+'|');
        doc.push('  <Variable name="'+p.name+'" direction="'+dir+'" type="'+p.data_type+'" initial="'+(val??'')+'">'+xml(p.description)+'</Variable>');
      }
      if(dir==='OUTPUT')for(const a of alarms)scl.push('      Alarm_'+a.alarm_id+' : BOOL; // '+a.alarm_name);
      scl.push('   END_VAR');
    });
    scl.push('','BEGIN','   // Add application logic here.');
    if(alarms.length)note.push('','## 告警输出','');
    for(const a of alarms){
      const [source,op,threshold]=a.condition.split(' ');
      const type=parameters.find(p=>p.name===source).data_type;
      scl.push('   #Alarm_'+a.alarm_id+' := #'+source+' '+op+' '+scalar(numeric(threshold,type,source),type)+';');
      note.push('- Alarm_'+a.alarm_id+' · '+md(a.alarm_name)+' · '+md(a.condition));
      doc.push('  <Alarm id="'+a.alarm_id+'" condition="'+xml(a.condition)+'">'+xml(a.alarm_name)+'</Alarm>');
    }
    note.push('','模式与周期用于记录需求。功能块只声明变量并计算告警，常规输出逻辑需另行实现。');
    scl.push('END_FUNCTION_BLOCK');
    doc.push('</Project>');
    return {scl:scl.join('\n')+'\n',json:JSON.stringify(data,null,2)+'\n',md:note.join('\n')+'\n',xml:doc.join('\n')+'\n'};
  }
  function load(raw){
    const data=JSON.parse(raw);
    const only=(o,keys)=>check(o && typeof o==='object' && Object.keys(o).every(k=>keys.includes(k)),'存在网页版未支持的字段，请使用 Python 版处理原文件');
    only(data,['project_name','control_mode','loop_time','parameters','alarms','outputs','custom_properties']);
    only(data.custom_properties,['block_name']);
    check(Array.isArray(data.outputs)&&!data.outputs.length,'不支持导入自定义输出表达式');
    check(Array.isArray(data.parameters)&&Array.isArray(data.alarms),'配置缺少变量或告警列表');
    data.parameters.forEach(p=>only(p,['name','data_type','param_type','description','default_value']));
    data.alarms.forEach((a,i)=>{
      only(a,['alarm_id','alarm_name','condition','level','message','enable']);
      check(a.enable===true && a.level==='WARNING' && a.alarm_id===i+1 && a.message===a.alarm_name,'请导入网页版导出的告警格式');
    });
    return normalize(data);
  }
  const api={types,directions,allowedComparisons,generate,load};
  if(typeof module!=='undefined')module.exports=api;
  else root.AutoCode=api;
})(globalThis);
