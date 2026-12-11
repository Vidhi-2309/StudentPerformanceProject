const $ = (id) => document.getElementById(id);
const filterIds = ["gender","group","lunch","preparation","search"];
let charts = {};
let currentRows = [];

function currentFilters() {
  return {gender:$("gender").value, group:$("group").value, lunch:$("lunch").value,
    preparation:$("preparation").value, search:$("search").value};
}
function queryString() {
  const p = new URLSearchParams();
  Object.entries(currentFilters()).forEach(([k,v]) => { if(v && v !== "All") p.set(k,v); });
  return p.toString();
}
async function api(url, options={}) {
  const response = await fetch(url, options);
  if(!response.ok) throw new Error(`Request failed (${response.status})`);
  return response.json();
}
function fillSelect(id, values) {
  $(id).innerHTML = values.map(v => `<option value="${escapeHtml(v)}">${escapeHtml(v === "All" ? "All" : v)}</option>`).join("");
}
function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
function makeChart(id, type, labels, datasets, extra={}) {
  if(charts[id]) charts[id].destroy();
  const ctx = $(id).getContext("2d");
  charts[id] = new Chart(ctx, {type, data:{labels,datasets}, options:{
    responsive:true, maintainAspectRatio:false,
    plugins:{legend:{display:false}, tooltip:{backgroundColor:"#292744",padding:11,cornerRadius:8}},
    scales: type === "doughnut" ? {} : {
      x:{grid:{display:false},ticks:{color:"#999bad",font:{size:9}},border:{display:false}},
      y:{beginAtZero:true,max:100,grid:{color:"#f0eff5"},ticks:{color:"#999bad",font:{size:9}},border:{display:false}}
    }, ...extra
  }});
}
async function loadOptions() {
  const o = await api("/api/options");
  fillSelect("gender",o.gender); fillSelect("group",o.group);
  fillSelect("lunch",o.lunch); fillSelect("preparation",o.preparation);
}
function updateKpis(d) {
  $("studentCount").textContent = d.count.toLocaleString();
  $("overallAverage").textContent = d.overall_average ?? "—";
  $("overallMeter").style.width = `${d.overall_average || 0}%`;
  $("topSubject").textContent = d.top_subject || "—";
  const excellent = d.performance?.["Excellent"] || 0;
  $("excellentCount").textContent = excellent.toLocaleString();
  $("excellentPercent").textContent = d.count ? `${(excellent/d.count*100).toFixed(1)}% of selected students` : "No matching records";
  $("updated").textContent = `Updated ${new Date().toLocaleTimeString([], {hour:"2-digit",minute:"2-digit"})}`;
}
function updateCharts(d) {
  makeChart("subjectChart","bar",d.subjects.map(x=>x.subject),[{data:d.subjects.map(x=>x.average),backgroundColor:["#8977ed","#b0a2f6","#5fc8ad"],borderRadius:7,barThickness:34}]);
  const order=["Excellent","Good","Developing","Needs support"];
  const vals=order.map(x=>d.performance?.[x]||0);
  const colors=["#48b99a","#8977ed","#f1ad62","#e98282"];
  makeChart("performanceChart","doughnut",order,[{data:vals,backgroundColor:colors,borderWidth:0,hoverOffset:5}],{cutout:"72%"});
  $("performanceLegend").innerHTML=order.map((x,i)=>`<span><i style="background:${colors[i]}"></i>${x}</span>`).join("");
  makeChart("genderChart","bar",d.by_gender.map(x=>x.gender),[{data:d.by_gender.map(x=>x.average),backgroundColor:["#a99af9","#65c9ae"],borderRadius:7,barThickness:35}]);
  makeChart("prepChart","bar",d.by_preparation.map(x=>x.preparation),[{data:d.by_preparation.map(x=>x.average),backgroundColor:["#f0b16b","#8876ec"],borderRadius:7,barThickness:38}]);
}
function renderRows(rows,total) {
  currentRows=rows;
  $("studentRows").innerHTML = rows.length ? rows.map((r,i)=>{
    const level=r.performance.toLowerCase().replaceAll(" ","-");
    return `<tr><td>${i+1}</td><td>${escapeHtml(r.gender)}</td><td>${escapeHtml(r.race_ethnicity)}</td><td>${escapeHtml(r.test_preparation_course)}</td><td class="score">${r.math_score}</td><td class="score">${r.reading_score}</td><td class="score">${r.writing_score}</td><td class="score">${Number(r.average_score).toFixed(1)}</td><td><span class="level ${level}">${escapeHtml(r.performance)}</span></td></tr>`;
  }).join("") : `<tr><td colspan="9">No records match these filters.</td></tr>`;
  $("tableFoot").textContent = `Showing ${rows.length} of ${total} matching records`;
}
async function refreshDashboard() {
  try {
    const qs=queryString();
    const [d,s]=await Promise.all([api(`/api/dashboard?${qs}`),api(`/api/students?${qs}&limit=1000`)]);
    updateKpis(d); updateCharts(d); renderRows(s.students,s.total);
  } catch(err) { console.error(err); $("studentRows").innerHTML=`<tr><td colspan="9">${escapeHtml(err.message)}</td></tr>`; }
}
let debounce;
filterIds.forEach(id => $(id).addEventListener(id==="search"?"input":"change",()=>{
  clearTimeout(debounce); debounce=setTimeout(refreshDashboard, id==="search"?250:0);
}));
$("resetBtn").addEventListener("click",()=>{filterIds.forEach(id=>$(id).value=id==="search"?"":"All");refreshDashboard();});
$("refreshBtn").addEventListener("click",refreshDashboard);
$("downloadBtn").addEventListener("click",()=>{
  if(!currentRows.length)return;
  const cols=Object.keys(currentRows[0]);
  const csv=[cols.join(","),...currentRows.map(r=>cols.map(c=>`"${String(r[c]??"").replaceAll('"','""')}"`).join(","))].join("\n");
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([csv],{type:"text/csv"}));a.download="student_performance_filtered.csv";a.click();URL.revokeObjectURL(a.href);
});
function addMessage(text,who) {
  const wrap=document.createElement("div");wrap.className=`message ${who==="user"?"user-message":"assistant-message"}`;
  const bubble=document.createElement("div");bubble.className="bubble";bubble.textContent=text;wrap.appendChild(bubble);
  $("chatMessages").appendChild(wrap);$("chatMessages").scrollTop=$("chatMessages").scrollHeight;return wrap;
}
async function askAI(question) {
  addMessage(question,"user");
  const loading=addMessage("Analyzing your current dataset…","assistant");
  $("chatInput").disabled=true;
  try {
    const result=await api("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({question,filters:currentFilters()})});
    loading.querySelector(".bubble").textContent=result.answer;
  } catch(e) {loading.querySelector(".bubble").textContent="Sorry, I couldn't reach the assistant. Please try again.";}
  $("chatInput").disabled=false;$("chatInput").focus();
}
$("chatForm").addEventListener("submit",e=>{e.preventDefault();const q=$("chatInput").value.trim();if(!q)return;$("chatInput").value="";askAI(q);});
document.querySelectorAll(".suggestion").forEach(b=>b.addEventListener("click",()=>askAI(b.textContent)));
(async()=>{try{await loadOptions();await refreshDashboard();}catch(e){console.error(e);}})();
