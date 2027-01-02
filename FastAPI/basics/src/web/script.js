const API = "http://127.0.0.1:8000";
const $ = (id) => document.getElementById(id);
const form = $("form");
let page = 1, editing = null;

function say(text, isError = false) {
  $("status").textContent = text;
  $("status").className = isError ? "error" : "";
}

async function api(path, method = "GET", body) {
  const res = await fetch(API + path, {
    method,
    headers: body && { "Content-Type": "application/json" },
    body: body && JSON.stringify(body),
  });
  const data = await res.json();
  if (!res.ok) {
    const d = data.detail;
    throw new Error(Array.isArray(d) ? d.map((e) => `${e.loc.at(-1)}: ${e.msg}`).join("; ") : d);
  }
  return data;
}

const toList = (obj) => Object.entries(obj).map(([id, s]) => ({ id, ...s }));

async function load() {
  const view = $("view").value;
  const q = $("query").value.trim();
  $("pager").hidden = view !== "page";
  try {
    let list = [];
    if (view === "page") {
      const r = await api(`/paginate?page=${page}&limit=5`);
      list = r.data;
      $("pageInfo").textContent = `Page ${page} of ${r.total_pages}`;
      $("prev").disabled = page <= 1;
      $("next").disabled = page >= r.total_pages;
    } else if (view === "filter") {
      list = toList(await api(`/filter?course=${encodeURIComponent(q)}`));
    } else if (view === "sort") {
      list = await api(`/sort?sort_by=${$("sortBy").value}&order=${$("order").value}`);
    } else if (q) {
      list = [{ id: q, ...(await api(`/students/${encodeURIComponent(q)}`)) }];
    }
    render(list);
  } catch (err) {
    render([]);
    // deleting the last row of the last page leaves us past the end
    if (view === "page" && page > 1) { page--; return load(); }
    say(err.message, true);
  }
}

function render(list) {
  $("rows").replaceChildren(...list.map((s) => {
    const tr = document.createElement("tr");
    for (const key of ["id", "name", "age", "email", "course", "marks"]) {
      tr.insertCell().textContent = s[key]; // textContent prevents HTML injection
    }
    const cell = tr.insertCell();
    cell.style.whiteSpace = "nowrap";
    const edit = Object.assign(document.createElement("button"), { textContent: "Edit" });
    const del = Object.assign(document.createElement("button"), { textContent: "Delete", className: "danger" });
    edit.onclick = () => startEdit(s);
    del.onclick = () => remove(s.id);
    cell.append(edit, del);
    return tr;
  }));
}

function startEdit(s) {
  editing = s.id;
  for (const key of ["id", "name", "age", "email", "course", "marks"]) form.elements[key].value = s[key];
  form.elements.id.readOnly = true;
  $("formTitle").textContent = `Edit ${s.id}`;
}

form.onreset = () => {
  editing = null;
  form.elements.id.readOnly = false;
  $("formTitle").textContent = "Add student";
};

form.onsubmit = async (e) => {
  e.preventDefault();
  const body = Object.fromEntries(new FormData(form));
  body.age = Number(body.age);
  body.marks = Number(body.marks);
  try {
    const r = editing
      ? await api(`/update/${encodeURIComponent(editing)}`, "PUT", body)
      : await api("/create", "POST", body);
    say(r.message);
    form.reset();
    load();
  } catch (err) {
    say(err.message, true);
  }
};

async function remove(id) {
  if (!confirm(`Delete student ${id}?`)) return;
  try {
    say((await api(`/delete/${encodeURIComponent(id)}`, "DELETE")).message);
    if (editing === id) form.reset();
    load();
  } catch (err) {
    say(err.message, true);
  }
}

$("view").onchange = () => {
  const v = $("view").value;
  $("query").hidden = !["filter", "find"].includes(v);
  $("sortBy").hidden = $("order").hidden = v !== "sort";
  $("query").value = "";
  page = 1;
  say("");
  load();
};
$("show").onclick = () => { say(""); load(); };
$("prev").onclick = () => { page--; load(); };
$("next").onclick = () => { page++; load(); };
load();
