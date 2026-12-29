(() => {
  const $=id=>document.getElementById(id);
  const api=window.AutoCode;
  const key='tia-autocode.draft.v1';
  const formats={
    scl:'SCL 接口与告警草稿，尚未编译。普通输出请另写业务逻辑。',
    json:'项目配置，可在本页导入，也可用 Python 版读取。',
    xml:'通用 XML 清单，仅用于数据交换，不是博途工程文件。',
    md:'供评审使用的变量表与告警说明。'
  };
  const tabs=[...document.querySelectorAll('[data-type]')];
  const picker=$('preset');
  let active='scl',files,baseline,selectedPreset;
  const notice=txt=>$('notice').textContent=txt;
  const make=tag=>document.createElement(tag);
  function preset(id) {
    const [title,block,name,type,limit,op,msg]={
      temp:['温度监测','FB_Temperature','feedback','REAL','95','>','温度偏高'],
      level:['液位监测','FB_Level','levelPct','INT','20','<','液位偏低'],
      signal:['状态检测','FB_Status','faulted','BOOL','true','=','设备故障']
    }[id];
    const parameters=[{name,data_type:type,param_type:'INPUT',default_value:null,description:title+'输入'}];
    if(id==='temp')parameters.unshift({name:'setpoint',data_type:'REAL',param_type:'INPUT',default_value:80,description:'目标温度 °C'});
    return {project_name:title,loop_time:.1,control_mode:'AUTO',custom_properties:{block_name:block},
      parameters,alarms:[{alarm_name:msg,condition:[name,op,limit].join(' ')}]};
  }
  function field(host,name,title,value,values) {
    const label=make('label'),cap=make('span'),box=make(values?'select':'input');
    cap.textContent=title;
    box.name=name;
    box.autocomplete='off';
    if(values) for(const opt of values)box.add(new Option(opt,opt));
    box.value=value??'';
    label.append(cap,box);
    host.append(label);
    return box;
  }
  const entries=id=>[...$(id).children];
  const value=(row,name)=>row.querySelector('[name="'+name+'"]').value;
  function addEntry(id){
    const row=make('div'),remove=make('button');
    row.className='entry'+(id==='alarms'?' alarm':'');
    remove.textContent='×';remove.className='remove';
    remove.setAttribute('aria-label',id==='alarms'?'删除告警':'删除变量');
    remove.onclick=()=>{row.remove();refreshSources();update(true);};
    $(id).append(row);
    return {row,remove};
  }
  function inputs(){
    return entries('variables').filter(r=>value(r,'param_type')==='INPUT').map(r=>value(r,'name')).filter(Boolean);
  }
  function refreshSources(before,after){
    for (const row of entries('alarms')){
      const source=row.querySelector('select');
      const selected=source.value===before?after:source.value;
      source.replaceChildren(new Option('选择输入',''),...inputs().map(v=>new Option(v,v)));
      source.value=selected||'';
    }
  }
  function variable(p){
    const {row,remove}=addEntry('variables');
    const name=field(row,'name','变量名',p.name);
    let original=name.value;
    name.addEventListener('change',()=>{
      refreshSources(original,name.value);
      original=name.value;
      update(true);
    });
    field(row,'param_type','方向',p.param_type,api.directions).onchange=()=>{refreshSources();update(true)};
    field(row,'data_type','类型',p.data_type,api.types);
    field(row,'default_value','初始值',p.default_value);
    field(row,'description','说明',p.description);
    row.append(remove);
  }
  function alarm(a){
    const {row,remove}=addEntry('alarms');
    const [source,op,n]=a.condition.split(' ');
    field(row,'source','输入变量',source,inputs());
    field(row,'op','运算符',op,api.allowedComparisons);
    field(row,'threshold','阈值',n);
    field(row,'alarm_name','告警名',a.alarm_name);
    row.append(remove);
  }
  // Compare the full configuration so a renamed or edited draft is never
  // mistaken for a built-in template just because the project name matches.
  const templateIds=new Map([...picker.options].filter(o=>o.value)
    .map(o=>[api.generate(preset(o.value)).json,o.value]));
  function rememberConfig(){
    baseline=files.json;
    selectedPreset=templateIds.get(baseline) || '';
    picker.value=selectedPreset;
  }
  function fill(project){
    $('variables').replaceChildren();$('alarms').replaceChildren();
    $('project').value=project.project_name;
    $('block').value=project.custom_properties.block_name;
    $('cycle').value=project.loop_time;
    $('mode').value=project.control_mode;
    project.parameters.forEach(variable);
    project.alarms.forEach(alarm);
    update();
    rememberConfig();
  }
  function current(){
    return {
      project_name:$('project').value, custom_properties:{block_name:$('block').value},
      loop_time:$('cycle').value,control_mode:$('mode').value,
      parameters:entries('variables').map(row=>Object.fromEntries([...row.querySelectorAll('input,select')].map(e=>[e.name,e.value]))),
      alarms:entries('alarms').map(row=>({alarm_name:value(row,'alarm_name'),condition:['source','op','threshold'].map(k=>value(row,k)).join(' ')}))
    };
  }
  function preview(){
    for(const tab of tabs)tab.setAttribute('aria-pressed',String(active===tab.dataset.type));
    if(!files)return;
    $('filename').textContent=$('block').value+'.'+active;
    $('hint').textContent=formats[active];
    $('result').replaceChildren();
    for(const line of files[active].trimEnd().split('\n')){
      const span=make('span');
      const parts=active==='scl'?line.split(/(\/\/.*|\b[A-Z][A-Z_]+\b)/g):[line];
      for(const part of parts){
        if(!part)continue;
        if(active==='scl' && (/^[A-Z_]+$/.test(part)||part.startsWith('//'))){
          const token=make(part.startsWith('//')?'i':'b');
          token.textContent=part;
          span.append(token);
        }else span.append(part);
      }
      $('result').append(span);
    }
  }
  function update(changed=false){
    if(changed)notice('');
    $('number').textContent=entries('variables').length;
    try {
      files=api.generate(current());
      $('status').textContent='✓ 配置校验通过';
      $('status').className='';
      preview();
    }catch(e){
      files=null;
      $('filename').textContent='';
      $('status').textContent='请修改配置';
      $('status').className='error';
      $('hint').textContent='修正问题后即可导出。';
      $('result').textContent=e.message;
    }
    for (const id of ['copy','save','download'])$(id).disabled=!files;
  }
  document.querySelector('.settings').oninput=e=>{if(e.target.id!=='preset')update(true)};
  $('add').onclick=()=>{
    const names=entries('variables').map(r=>value(r,'name').toLowerCase());
    let i=1;
    while(names.includes('input'+i))i++;
    variable({name:'input'+i,data_type:'REAL',param_type:'INPUT'});
    refreshSources();update(true);
  };
  $('rule').onclick=()=>{
    const input=inputs()[0];
    const type=entries('variables').find(r=>value(r,'name')===input);
    const bool=type && value(type,'data_type')==='BOOL';
    alarm({alarm_name:'新告警',condition:(input||'')+(bool?' = true':' > 0')});
    update(true);
  };
  const confirmReplace=()=>files?.json===baseline || confirm('替换尚未保存的编辑内容？');
  picker.onchange=()=>{
    const next=picker.value;
    if(!next || next===selectedPreset || !confirmReplace()){
      picker.value=selectedPreset;
      return;
    }
    fill(preset(next));
    notice('');
  };
  $('save').onclick=()=>{
    try { localStorage.setItem(key,files.json);rememberConfig();notice('草稿已保存在此浏览器。'); }
    catch { notice('本机存储不可用，请下载 JSON 备份。'); }
  };
  $('import').onclick=()=>$('upload').click();
  $('upload').onchange=async()=>{
    try{
      const f=$('upload').files[0];if(!f)return;
      if(f.size>1024*1024)throw Error('文件大小不能超过 1 MB');
      const data=api.load(await f.text());
      if(confirmReplace()){fill(data);notice('已导入，点击保存可更新本机草稿。');}
    }catch(e){notice('导入失败。'+e.message);}
    finally{$('upload').value='';}
  };
  for(const tab of tabs)tab.onclick=()=>{active=tab.dataset.type;preview();$('result').scrollTop=0;};
  $('copy').onclick=async()=>{
    try{await navigator.clipboard.writeText(files[active]);$('copy').textContent='已复制';setTimeout(()=>$('copy').textContent='复制',1500);}
    catch{notice('剪贴板不可用，请使用下载文件。');}
  };
  $('download').onclick=()=>{
    const a=make('a');
    a.download=$('filename').textContent;
    const text=active==='scl'?'\uFEFF'+files.scl.replaceAll('\n','\r\n'):files[active];
    a.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));
    a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000);
  };
  fill(preset('temp'));
  try {
    const draft=localStorage.getItem(key);
    if(draft){fill(api.load(draft));notice('已恢复本机草稿。');}
  } catch { notice('无法读取本机草稿，已载入温度示例。'); }
})();
