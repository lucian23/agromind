
// ========== DATA STORE ==========
const STORAGE_KEY = 'agromind_data';

function loadData() {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
    return getDefaultData();
}

function saveData(data) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
}

function getDefaultData() {
    return {
        crops: [
            {id:1, name:'Tomate', category:'Legume', season:'Primavara-Vara', soil:'Lutos-argilos, bine drenat', water:'Moderat, 2-3 ori/saptamana'},
            {id:2, name:'Cartofi', category:'Legume', season:'Primavara', soil:'Lutos-nisipos, acid', water:'Moderat, 3-4 ori/saptamana'},
            {id:3, name:'Grau', category:'Cereale', season:'Toamna', soil:'Chernozem, fertil', water:'Redus, doar in perioade secetoase'},
            {id:4, name:'Mar', category:'Fructe', season:'Primavara', soil:'Lutos, pH 6-7', water:'Moderat, irigare la 7-10 zile'},
            {id:5, name:'Busuioc', category:'Plante aromatice', season:'Vara', soil:'Uscat, bine drenat', water:'Redus, nu suporta exces'}
        ],
        diseases: [
            {id:1, name:'Mana tomatei', symptoms:['pete maro pe frunze','mucegai gri pe fata inferioara','ingalbenire'], treatment:'Fungicide pe baza de cupru. Eliminare frunze afectate.', affected:['Tomate','Cartofi']},
            {id:2, name:'Rugina grau', symptoms:['pustule portocalii','ingalbenire frunze','ofilire'], treatment:'Fungicide triazolice. Rotatia culturilor.', affected:['Grau']},
            {id:3, name:'Afide (paduchele plantelor)', symptoms:['frunze rasucite','substanta lipicioasa','prezenta insecte mici verzi'], treatment:'Sapun insecticid sau extract de urzica.', affected:['Tomate','Cartofi','Mar']},
            {id:4, name:'Putregaiul cenusiu', symptoms:['pete cenusii pe fructe','mucegai fluffos','cadere prematura'], treatment:'Ventilare, evitare umezeala. Fungicide.', affected:['Tomate','Legume']},
            {id:5, name:'Fainarea marului', symptoms:['depuneri albe pe frunze','deformare','cadere prematura'], treatment:'Fungicide sistemice. Soiuri rezistente.', affected:['Mar','Piersic']}
        ],
        fertilizers: [
            {name:'NPK 20-20-20', n:20, p:20, k:20, price:15},
            {name:'NPK 15-15-15', n:15, p:15, k:15, price:12},
            {name:'Azotat de amoniu', n:34, p:0, k:0, price:8},
            {name:'Superfosfat', n:0, p:20, k:0, price:10},
            {name:'Sulfat de potasiu', n:0, p:0, k:50, price:14}
        ],
        journal: [],
        lastId: {crop:5, disease:5}
    };
}

let DATA = loadData();

// ========== NAVIGATION ==========
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', e => {
        e.preventDefault();
        const page = link.dataset.page;
        showPage(page);
        document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
        link.classList.add('active');
    });
});

function showPage(page) {
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    const el = document.getElementById(page + '-page');
    if (el) el.classList.add('active');
    if (page === 'dashboard') renderDashboard();
    if (page === 'crops') renderCrops();
    if (page === 'diseases') renderDiseases();
    if (page === 'journal') renderJournal();
    if (page === 'charts') renderCharts();
}

// ========== DASHBOARD ==========
function renderDashboard() {
    document.getElementById('dash-crops-count').querySelector('.card-value').textContent = DATA.crops.length;
    document.getElementById('dash-entries-count').querySelector('.card-value').textContent = DATA.journal.length;
    document.getElementById('dash-diseases-count').querySelector('.card-value').textContent = DATA.diseases.length;

    const month = new Date().getMonth();
    const recs = [];
    if (month >= 2 && month <= 4) recs.push('🌱 Sezon de semanat: tomate, ardei, vinete');
    if (month >= 3 && month <= 5) recs.push('🌾 Grau: monitorizare rugina, primul tratament fungicid');
    if (month >= 5 && month <= 7) recs.push('☀️ Irigare regulata, protectie impotriva secetei');
    if (month >= 8 && month <= 9) recs.push('🍎 Recoltare mere, atentie la fainare');
    if (month >= 8 && month <= 10) recs.push('🥔 Recoltare cartofi, depozitare in conditii uscate');
    if (month === 10 || month === 11) recs.push('🌾 Semanat grau de toamna');
    if (recs.length === 0) recs.push('📋 Revizuieste planul de ingrasaminte pentru anul urmator');

    document.getElementById('seasonal-recommendations').innerHTML = recs.map(r =>
        `<div class="list-item"><p>${r}</p></div>`
    ).join('');
}

// ========== CROPS ==========
function renderCrops() {
    const filter = document.getElementById('crop-filter').value;
    const search = document.getElementById('crop-search').value.toLowerCase();
    let items = DATA.crops;
    if (filter) items = items.filter(c => c.category === filter);
    if (search) items = items.filter(c => c.name.toLowerCase().includes(search) || c.season.toLowerCase().includes(search));

    document.getElementById('crops-list').innerHTML = items.map(c => `
        <div class="list-item">
            <div>
                <h4>${c.name} <span class="tag">${c.category}</span></h4>
                <p>Sezon: ${c.season} | Sol: ${c.soil} | Apa: ${c.water}</p>
            </div>
            <button onclick="deleteCrop(${c.id})" style="background:#ef4444;color:white;border:none;border-radius:6px;padding:6px 12px;cursor:pointer;">Sterge</button>
        </div>
    `).join('');
}

document.getElementById('crop-search').addEventListener('input', renderCrops);
document.getElementById('crop-filter').addEventListener('change', renderCrops);

document.getElementById('crop-form').addEventListener('submit', e => {
    e.preventDefault();
    DATA.lastId.crop++;
    DATA.crops.push({
        id: DATA.lastId.crop,
        name: document.getElementById('crop-name').value,
        category: document.getElementById('crop-category').value,
        season: document.getElementById('crop-season').value,
        soil: document.getElementById('crop-soil').value,
        water: document.getElementById('crop-water').value
    });
    saveData(DATA);
    renderCrops();
    e.target.reset();
});

function deleteCrop(id) {
    DATA.crops = DATA.crops.filter(c => c.id !== id);
    saveData(DATA);
    renderCrops();
}

// ========== DISEASES ==========
function renderDiseases() {
    const search = document.getElementById('disease-search').value.toLowerCase();
    let items = DATA.diseases;
    if (search) items = items.filter(d => d.name.toLowerCase().includes(search) || d.symptoms.some(s => s.includes(search)));

    document.getElementById('diseases-list').innerHTML = items.map(d => `
        <div class="list-item">
            <div>
                <h4>${d.name}</h4>
                <p>Simptome: ${d.symptoms.join(', ')}</p>
                <p style="margin-top:4px;"><strong>Tratament:</strong> ${d.treatment}</p>
            </div>
            <span class="tag">${d.affected.join(', ')}</span>
        </div>
    `).join('');

    // Symptoms checkboxes
    const allSymptoms = [...new Set(DATA.diseases.flatMap(d => d.symptoms))];
    document.getElementById('symptoms-check').innerHTML = allSymptoms.map(s =>
        `<label><input type="checkbox" value="${s}"> ${s}</label>`
    ).join('');
}

document.getElementById('disease-search').addEventListener('input', renderDiseases);

document.getElementById('diagnose-btn').addEventListener('click', () => {
    const checked = [...document.querySelectorAll('#symptoms-check input:checked')].map(cb => cb.value);
    if (checked.length === 0) {
        document.getElementById('diagnosis-result').innerHTML = '<p>Selecteaza cel putin un simptom.</p>';
        return;
    }
    const matches = DATA.diseases.map(d => {
        const score = d.symptoms.filter(s => checked.includes(s)).length;
        return { ...d, score, pct: Math.round((score / d.symptoms.length) * 100) };
    }).filter(d => d.score > 0).sort((a, b) => b.score - a.score);

    if (matches.length === 0) {
        document.getElementById('diagnosis-result').innerHTML = '<p>Nicio boala corespunzatoare gasita.</p>';
        return;
    }
    document.getElementById('diagnosis-result').innerHTML = `
        <div class="result-box">
            <h4>Rezultat diagnostic:</h4>
            ${matches.slice(0,3).map(m => `
                <p><strong>${m.name}</strong> - ${m.pct}% potrivire</p>
                <p>Simptome potrivite: ${m.symptoms.filter(s => checked.includes(s)).join(', ')}</p>
                <p>Tratament: ${m.treatment}</p>
                <hr style="border:none;border-top:1px solid #e2e8f0;margin:8px 0;">
            `).join('')}
        </div>
    `;
});

// ========== FERTILIZER ==========
document.getElementById('calc-fert-btn').addEventListener('click', () => {
    const cropType = document.getElementById('fert-crop-type').value;
    const area = parseFloat(document.getElementById('fert-area').value) || 0;
    const fertName = document.getElementById('fert-type').value;
    const fert = DATA.fertilizers.find(f => f.name === fertName);
    if (!fert || area <= 0) return;

    const rates = { legume: 0.05, cereale: 0.03, fructe: 0.04 };
    const rate = rates[cropType] || 0.04;
    const qty = Math.round(area * rate * 10) / 10;
    const cost = Math.round(qty * fert.price * 100) / 100;

    document.getElementById('fert-result').innerHTML = `
        <p><strong>Cultură:</strong> ${cropType}</p>
        <p><strong>Suprafață:</strong> ${area} m²</p>
        <p><strong>Îngrășământ:</strong> ${fertName}</p>
        <p><strong>Cantitate necesară:</strong> ${qty} kg</p>
        <p><strong>Cost estimat:</strong> ${cost} RON</p>
        <p><strong>Compoziție:</strong> N=${fert.n}% P=${fert.p}% K=${fert.k}%</p>
    `;
});

// ========== JOURNAL ==========
function renderJournal() {
    const list = document.getElementById('journal-list');
    if (DATA.journal.length === 0) {
        list.innerHTML = '<p style="color:#64748b;">Nicio intrare in jurnal. Adauga prima recolta!</p>';
        return;
    }
    list.innerHTML = DATA.journal.slice().reverse().map((j, idx) => `
        <div class="list-item">
            <div>
                <h4>${j.crop} - ${j.qty} kg</h4>
                <p>${j.date} | ${j.notes || 'Fara observatii'}</p>
            </div>
            <button onclick="deleteJournal(${DATA.journal.length - 1 - idx})" style="background:#ef4444;color:white;border:none;border-radius:6px;padding:6px 12px;cursor:pointer;">Sterge</button>
        </div>
    `).join('');
}

document.getElementById('journal-form').addEventListener('submit', e => {
    e.preventDefault();
    DATA.journal.push({
        crop: document.getElementById('j-crop').value,
        date: document.getElementById('j-date').value,
        qty: parseFloat(document.getElementById('j-qty').value),
        notes: document.getElementById('j-notes').value
    });
    saveData(DATA);
    renderJournal();
    e.target.reset();
});

function deleteJournal(idx) {
    DATA.journal.splice(idx, 1);
    saveData(DATA);
    renderJournal();
}

// ========== CHARTS ==========
function renderCharts() {
    const year = document.getElementById('chart-year').value;
    const cropFilter = document.getElementById('chart-crop').value;

    const cropSelect = document.getElementById('chart-crop');
    const crops = [...new Set(DATA.journal.map(j => j.crop))];
    cropSelect.innerHTML = '<option value="">Toate culturile</option>' + crops.map(c => `<option value="${c}">${c}</option>`).join('');
    if (cropFilter) cropSelect.value = cropFilter;

    let entries = DATA.journal.filter(j => j.date.startsWith(year));
    if (cropFilter) entries = entries.filter(j => j.crop === cropFilter);

    const monthly = {};
    for (let i = 1; i <= 12; i++) monthly[i] = 0;
    entries.forEach(j => {
        const m = parseInt(j.date.split('-')[1]);
        monthly[m] += j.qty;
    });

    const canvas = document.getElementById('harvest-chart');
    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    const months = ['Ian','Feb','Mar','Apr','Mai','Iun','Iul','Aug','Sep','Oct','Noi','Dec'];
    const values = Object.values(monthly);
    const max = Math.max(...values, 1);
    const barWidth = 50;
    const gap = 16;
    const startX = 40;
    const startY = 350;
    const chartH = 300;

    // Axes
    ctx.strokeStyle = '#e2e8f0';
    ctx.beginPath();
    ctx.moveTo(startX, startY);
    ctx.lineTo(startX + 12 * (barWidth + gap), startY);
    ctx.stroke();

    // Bars
    values.forEach((v, i) => {
        const h = (v / max) * chartH;
        const x = startX + i * (barWidth + gap);
        const y = startY - h;

        ctx.fillStyle = '#3b82f6';
        ctx.fillRect(x, y, barWidth, h);

        ctx.fillStyle = '#64748b';
        ctx.font = '12px sans-serif';
        ctx.fillText(months[i], x + 10, startY + 20);
        if (v > 0) {
            ctx.fillStyle = '#0f172a';
            ctx.fillText(v.toFixed(1), x + 5, y - 5);
        }
    });

    ctx.fillStyle = '#0f172a';
    ctx.font = 'bold 14px sans-serif';
    ctx.fillText(`Recolte ${year}${cropFilter ? ' - ' + cropFilter : ''} (kg)`, startX, 30);
}

document.getElementById('chart-year').addEventListener('change', renderCharts);
document.getElementById('chart-crop').addEventListener('change', renderCharts);

// ========== INIT ==========
renderDashboard();
