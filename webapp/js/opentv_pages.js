// webapp/js/opentv_pages.js — Full-screen Templates & Node Workflows pages.

const OTV_META = {
  'case-neon-rain': { ar: 'دراما غموض في ليلة ممطرة: مقاتل/بطل يواجه عاصفة وبرق أحمر على حافة جبل مع إضاءة نيون وسيف مضيء.', aspect: '9:16 عمودي', video: 'examples/short-drama-neon-rain/final.mp4', poster: 'examples/short-drama-neon-rain/thumb-1.webp' },
  'case-cyber-changan': { ar: 'أنمي/كوميك متحرك: مبارز برداء أبيض وسط الضباب والبرق يطلق مئات السيوف المضيئة فوق معبد قديم.', aspect: '9:16 عمودي', video: 'examples/comic-drama-cyber-changan/final.mp4', poster: 'examples/comic-drama-cyber-changan/thumb-1.webp' },
  'case-xianxia-sword': { ar: 'مقطع كوميك خيالي ملحمي: محارب يصد عاصفة رعدية بمصفوفة سيوف طائرة مع لقطة كاميرا صاعدة.', aspect: '9:16 عمودي', video: 'examples/comic-drama-cyber-changan/final.mp4', poster: 'skills/opentv-comic-drama/assets/cover.webp' },
  'case-twist-revenge': { ar: 'دراما قصيرة (تويست): في قاعة فخمة الجميع يسخر من البطلة، ثم ترفع بطاقة VIP سوداء وسط دهشة الحضور.', aspect: '9:16 عمودي', poster: 'skills/short-drama-hook-rewriter/assets/cover.webp' },
  'case-digital-lipsync': { ar: 'مشهد خيال علمي: آلي ثقيل (Mecha) يسير وسط عاصفة رملية حمراء باتجاه برج ضخم مدمر.', aspect: '16:9 أفقي', poster: 'skills/character-casting-turnaround/assets/cover.webp' },
  'case-ab-compare': { ar: 'إعلان/أكشن خيال علمي: آلي مدرع يشتعل مفاعله الأزرق ويتقدم وسط الغبار مع تتبع كاميرا منخفض.', aspect: '16:9 أفقي', poster: 'skills/prompt-diagnose-aspect-reframe/assets/cover.webp' },
  'case-mecha-wasteland': { ar: 'كوميك خيال علمي عريض: آلي حربي في صحراء عاصفة يشغل محركاته نحو برج عملاق.', aspect: '16:9 أفقي', poster: 'skills/anime-keyframe-motion-director/assets/cover.webp' },
  'case-talking-fruit': { ar: 'فواكه لطيفة تتكلم (3D): فراولة ومانجو بعيون وتعابير مضحكة يتحدثان في المطبخ — مثالي لمزامنة الشفاه على H3.', aspect: '9:16 عمودي', poster: 'skills/opentv-short-drama/assets/cover.webp' },
  'case-midnight-call': { ar: 'تشويق نفسي (3 فجراً): فتاة وحيدة في مترو فارغ ومضاء بإضاءة متقطعة تحدق في رسالة غامضة على هاتفها.', aspect: '9:16 عمودي', poster: 'skills/cinematic-shot-designer/assets/cover.webp' },
  'tpl-neon-rain': { ar: 'دراما قصيرة 3 لقطات: محقق في شارع نيون ممطر يتلقى شريحة مشفرة مع تقريب بطيء للعينين وانعكاس المطر.', aspect: '9:16 عمودي', video: 'examples/short-drama-neon-rain/final.mp4', poster: 'examples/short-drama-neon-rain/thumb-1.webp' },
  'tpl-cyber-changan': { ar: 'كوميك سايبربانك شرقي: مقاتل بذراع ميكانيكية مضيئة فوق أسطح مدينة مضاءة بالفوانيس الهولوغرامية.', aspect: '9:16 عمودي', video: 'examples/comic-drama-cyber-changan/final.mp4', poster: 'examples/comic-drama-cyber-changan/thumb-1.webp' },
  'short-drama': { ar: 'قالب دراما قصيرة (4 مراحل): خطاف أول 3 ثوانٍ ← صراع ← مفاجأة ← نهاية مشوقة.', aspect: '9:16 عمودي', video: 'examples/short-drama-neon-rain/final.mp4', poster: 'examples/short-drama-neon-rain/thumb-1.webp' },
  'comic-drama': { ar: 'قالب كوميك متحرك (4 مراحل): لوحة افتتاحية قوية ← ظهور الشخصية ← ذروة الحركة ← تشويق.', aspect: '9:16 عمودي', video: 'examples/comic-drama-cyber-changan/final.mp4', poster: 'examples/comic-drama-cyber-changan/thumb-1.webp' },
  'commercial': { ar: 'قالب إعلان منتج 15 ثانية: جذب الانتباه ← لقطة ماكرو للمنتج ← إثبات/مقارنة ← دعوة للشراء.', aspect: '9:16 عمودي', poster: 'skills/commerce-ugc-15s-ad/assets/cover.webp' },
  'game-ad': { ar: 'قالب إعلان لعبة: بداية تحدي ← استعراض القوة ← مواجهة الزعيم ← نهاية قوية.', aspect: '16:9 أفقي', poster: 'skills/game-pv-trailer-builder/assets/cover.webp' },
  'pet-ip': { ar: 'قالب فيديو حيوانات أليفة: لقطة لطيفة ← موقف طريف ← تحول دافئ ← خاتمة مميزة.', aspect: '9:16 عمودي', poster: 'skills/opentv-short-drama/assets/cover.webp' },
  'music-mv': { ar: 'قالب فيديو كليب: مقدمة جوية ← دخول على الإيقاع ← مونتاج الكورس ← ختام.', aspect: '16:9 أفقي', poster: 'skills/music-mv-beat-storyboard/assets/cover.webp' },
  'workflow': { ar: 'سير عمل متعدد المسارات: إدخال الفكرة/الصور ← توليد متوازٍ ← مزامنة صوت وشفاه ← دمج نهائي.', aspect: '16:9 أفقي', poster: 'skills/opentv-director/assets/cover.webp' },
};

let _otvPageData = null;
let _otvPageCat = 'all';
const _otvPageOpenPreviews = new Set();
const _otvPageLangEn = new Set();

const _OTV_SKILL_AR = {
  'opentv-director': 'مخرج ذكي شامل: يحوّل فكرتك إلى خطة مشاهد ولقطات مترابطة جاهزة للتوليد.',
  'opentv-short-drama': 'إخراج دراما قصيرة عمودية 9:16: خطاف أول 3 ثوانٍ، تصعيد، ومفاجأة نهاية الحلقة.',
  'opentv-comic-drama': 'إخراج كوميك متحرك (مانجا/أنمي): لوحات فنية متناسقة مع حركة وكلام.',
  'product-hero-commercial': 'إعلان منتج فاخر: لقطات استوديو، ماكرو للخامات، وإبراز شكل المنتج بدقة.',
  'commerce-ugc-15s-ad': 'إعلان UGC تسويقي 15 ثانية (9:16): خطاف 3 ثوانٍ ← استعراض المنتج ← إقناع ← CTA.',
  'character-casting-turnaround': 'تثبيت وتصميم الشخصية: استخراج الشخصيات من النص وتوحيد ملامحها وملابسها.',
  'cinematic-shot-designer': 'مصمم لقطات سينمائية: يضبط زاوية الكاميرا، العدسة، الإضاءة، وحركة الكاميرا.',
  'action-choreography-director': 'مخرج مشاهد أكشن وقتال ومطاردات: لقطات متماسكة مكانياً وحركة سريعة واضحة.',
  'anime-keyframe-motion-director': 'مخرج أنمي وكرتون: تصميم إطارات مفتاحية بأسلوب cel-shaded وحركة سلسة.',
  'music-mv-beat-storyboard': 'مخرج فيديو كليب إيقاعي: توزيع اللقطات على نبض الأغنية (المقاطع والكورس).',
  'short-drama-hook-rewriter': 'كاتب خطاف الدراما القصيرة: يعيد كتابة أول 3 ثوانٍ لتجذب المشاهد بقوة.',
  'storyboard-script-breakdown': 'تفكيك السيناريو إلى جدول لقطات منظم مع ضبط مدة كل لقطة.',
  'prompt-diagnose-aspect-reframe': 'تشخيص وتحسين البرومبت وإعادة ضبط الكادر بين 9:16 و16:9 و1:1.',
  'game-pv-trailer-builder': 'بناء تريلر وإعلان ألعاب فيديو: لقطات حماسية وبطاقات عناوين.',
  'canvas-asset-wiring-auditor': 'مدقق ربط المشاهد والأصول: يفحص تناسق المقاسات والمدد واللقطات.',
  'opentv-drama-adaptation': 'تحليل قصة أو فيديو مرجعي وتحويله إلى خطة إنتاج دراما قابلة للتعديل.',
  'opentv-3d-sculta': 'تخطيط مشاهد وأماكن ثلاثية الأبعاد لتثبيت المكان عبر عدة لقطات.',
  'opentv-cli': 'تشغيل وأتمتة إنتاج الفيديو والمشاريع خطوة بخطوة.',
};

const _OTV_SURFACE_AR = {
  'Cinematic': 'مشهد سينمائي',
  'Marketing': 'إعلان وتسويق',
  'Data': 'رسوم بيانات متحركة',
  'Travel': 'سفر وخرائط',
  'Short Form': 'فيديو قصير سريع',
  'General': 'مشهد فيديو إبداعي',
  'Infographic': 'إنفوجرافيك احترافي',
  'App / Web Design': 'تصميم واجهة تطبيق/موقع',
  'Game UI': 'واجهة ولقطة لعبة',
  'Illustration': 'رسم وتوضيح فني',
  'Profile / Avatar': 'صورة شخصية / أفاتار',
  'Social Media Post': 'تصميم بوست سوشيال ميديا',
};

function _otvGetDesc(item, meta) {
  const showEn = _otvPageLangEn.has(item.id);
  const enDesc = item.subtitle || meta.ar || '';
  if (showEn) return { text: enDesc, isEn: true };
  if (meta.ar) return { text: meta.ar, isEn: false };
  if (_OTV_SKILL_AR[item.id]) return { text: _OTV_SKILL_AR[item.id], isEn: false };
  const catAr = _OTV_SURFACE_AR[item._rawCat || ''] || (item._surface === 'image' ? 'قالب تصميم صورة' : 'قالب مشهد فيديو');
  const asp = item.aspect_ratio || '16:9';
  return { text: `${catAr} (${asp}): ${item.title || item.id} — اضغط «EN» لعرض الوصف الإنجليزي الأصلي أو «معاينة» لرؤية اللقطات.`, isEn: false };
}

function otvToggleCardLang(id) {
  if (_otvPageLangEn.has(id)) _otvPageLangEn.delete(id);
  else _otvPageLangEn.add(id);
  otvPageRender();
}

function _esc(s) {
  return typeof escapeHtml === 'function' ? escapeHtml(s) : String(s || '').replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
}

function _otvItems() {
  if (!_otvPageData) return [];
  const cases = (_otvPageData.featured_cases || []).map(x => ({ ...x, _cat: x.category || 'workflow' }));
  const comm = (_otvPageData.community_templates || []).map(x => ({ ...x, _cat: x.kind || 'workflow' }));
  const cats = (_otvPageData.categories || []).map(c => ({
    id: c.id,
    _cat: c.id,
    title: c.name,
    subtitle: (c.structure || []).join(' → '),
    prompts: (c.structure || []).map(s => `${c.name}: ${s}`),
  }));
  const skills = (_otvPageData.skills || []).map(s => ({
    id: s.id,
    _cat: 'skills',
    title: s.titleEn || s.id,
    subtitle: s.summaryEn || '',
    aspect_ratio: (s.aspectRatios && s.aspectRatios[0]) || '9:16',
    _poster: s.coverImage ? `skills/${s.id}/${s.coverImage}` : '',
    prompts: [s.starterPromptEn || s.summaryEn || s.titleEn || s.id],
  }));
  const ptpls = (_otvPageData.prompt_templates || []).map(p => {
    const raw = String(p.prompt || p.summary || '').trim();
    const lines = raw.split(/\r?\n/).map(x => x.trim()).filter(x => /^(Scene:|Shot |\[Shot|Clip )/i.test(x));
    let vurl = p.previewVideoUrl || '';
    if (vurl.includes('cloudflarestream.com') && vurl.endsWith('/downloads/default.mp4')) {
      vurl = vurl.replace('/downloads/default.mp4', '/manifest/video.m3u8');
    }
    return {
      id: p.id,
      _cat: p.surface === 'image' ? 'image' : 'video',
      _rawCat: p.category || '',
      _surface: p.surface || 'video',
      title: p.title || p.id,
      subtitle: p.summary || '',
      aspect_ratio: p.aspect || '16:9',
      _videoUrl: vurl,
      _posterUrl: p.previewImageUrl || '',
      prompts: lines.length >= 2 ? lines : [raw || p.title || p.id],
    };
  });
  return [...cases, ...comm, ...ptpls, ...cats, ...skills];
}

function _resolvePreferredVideoEngine() {
  try {
    const otv = localStorage.getItem('phos_otv_engine');
    if (otv === 'h3' || otv === 'ltx' || otv === 'auto') return otv;
  } catch (e) {}
  if (typeof _savedVideoEngine === 'function') {
    try { if (_savedVideoEngine() === 'h3') return 'h3'; } catch (e) {}
  }
  if (typeof currentEngine === 'function' && currentEngine() === 'h3') return 'h3';
  return 'ltx';
}

function otvOnEngineChange(val) {
  try { localStorage.setItem('phos_otv_engine', val); } catch (e) {}
  otvPageRender();
}

function _syncPageEngine(selectId) {
  const sel = document.getElementById(selectId);
  if (!sel) return 'ltx';
  const cur = _resolvePreferredVideoEngine();
  sel.value = cur;
  return cur;
}

async function templatesPageEnter() {
  _syncPageEngine('otvPageEngine');
  if (!_otvPageData) {
    try {
      const r = await (await fetch('/storyboard/opentv-templates')).json();
      if (r && r.ok) _otvPageData = r;
    } catch (e) {}
  }
  otvPageRender();
}

function otvPageFilter(cat) {
  _otvPageCat = cat || 'all';
  document.querySelectorAll('#otvPageCats .pill-btn').forEach(b => {
    b.classList.toggle('active', b.dataset.otvCat === _otvPageCat);
  });
  otvPageRender();
}

function otvPageTogglePreview(id) {
  if (_otvPageOpenPreviews.has(id)) _otvPageOpenPreviews.delete(id);
  else _otvPageOpenPreviews.add(id);
  otvPageRender();
}

function otvPageRender() {
  const grid = document.getElementById('otvPageGrid');
  const count = document.getElementById('otvPageCount');
  if (!grid) return;
  const all = _otvItems();
  const filtered = _otvPageCat === 'all' ? all : all.filter(x => x._cat === _otvPageCat);
  if (count) count.textContent = all.length ? `${filtered.length} قالب` : '';
  if (!filtered.length) {
    grid.innerHTML = '<div style="opacity:.7;padding:20px">لا توجد قوالب مطابقة.</div>';
    return;
  }
  const engVal = (document.getElementById('otvPageEngine') || {}).value || 'ltx';
  const engLabel = engVal === 'h3' ? 'H3' : (engVal === 'ltx' ? 'LTX-2.5' : 'Auto');
  grid.innerHTML = filtered.map(item => {
    const meta = OTV_META[item.id] || {};
    const descObj = _otvGetDesc(item, meta);
    const desc = descObj.text;
    const aspect = meta.aspect || (item.aspect_ratio === '9:16' ? '9:16 عمودي' : '16:9 أفقي');
    const prompts = (item.prompts || []).filter(p => String(p).trim());
    const shotCount = prompts.length || 4;
    const isOpen = _otvPageOpenPreviews.has(item.id);
    const poster = meta.poster || item._poster || '';
    const videoSrc = meta.video ? `/storyboard/opentv-media?file=${encodeURIComponent(meta.video)}` : (item._videoUrl || '');
    const posterSrc = poster ? `/storyboard/opentv-media?file=${encodeURIComponent(poster)}` : (item._posterUrl || '');
    const mediaHtml = videoSrc
      ? `<div class="otv-full-media" id="otvMedia_${_esc(item.id)}">
          <div class="otv-media-btns">
            <button type="button" class="otv-media-btn" onclick="otvOpenMediaModal('${_esc(item.id)}')">تكبير ⛶</button>
            <button type="button" class="otv-media-btn" onclick="otvToggleFit('${_esc(item.id)}', this)">ملء</button>
          </div>
          <video src="${_esc(videoSrc)}" ${posterSrc ? `poster="${_esc(posterSrc)}"` : ''} controls muted loop playsinline preload="metadata" onerror="if(this.poster){var im=document.createElement('img');im.src=this.poster;this.replaceWith(im);}"></video>
        </div>`
      : (posterSrc ? `<div class="otv-full-media" id="otvMedia_${_esc(item.id)}">
          <div class="otv-media-btns">
            <button type="button" class="otv-media-btn" onclick="otvOpenMediaModal('${_esc(item.id)}')">تكبير ⛶</button>
            <button type="button" class="otv-media-btn" onclick="otvToggleFit('${_esc(item.id)}', this)">ملء</button>
          </div>
          <img src="${_esc(posterSrc)}" alt="${_esc(item.title || item.id)}" loading="lazy">
        </div>` : '');
    const previewHtml = isOpen ? `
      <div class="sb-opentv-preview">
        ${prompts.map((p, i) => `<div class="sb-opentv-preview-shot"><b>لقطة ${i + 1}:</b> ${_esc(p)}</div>`).join('')}
      </div>` : '';
    const isImageTpl = (item._surface === 'image' || item._cat === 'image');
    const isSkillTpl = (item._cat === 'skills');
    const actionBtn = isImageTpl
      ? `<button type="button" class="primary-btn" onclick="otvPageSendToImage('${_esc(item.id)}')">إرسال للصور (FLUX 3)</button>`
      : (isSkillTpl
        ? `<button type="button" class="primary-btn" onclick="otvOpenAiEdit('${_esc(item.id)}')">تطبيق المهارة على فكرتي ✨</button>`
        : `<button type="button" class="primary-btn" onclick="otvPageCreate('${_esc(item.id)}')">إنشاء بـ ${engLabel}</button>`);
    return `
      <div class="otv-full-card">
        <div>
          ${mediaHtml}
          <div class="otv-full-card-title">${_esc(item.title || item.id)}</div>
          <div class="sb-opentv-meta">
            <span class="sb-opentv-pill">${isImageTpl ? 'صورة · FLUX 3' : _esc(aspect)}</span>
            <span class="sb-opentv-pill">${isImageTpl ? 'مودل الصور' : `${shotCount} لقطات`}</span>
          </div>
          <div class="otv-desc-row">
            <p class="otv-full-card-desc" style="margin:0;flex:1">${_esc(desc)}</p>
            <button type="button" class="ghost-btn otv-lang-btn" onclick="otvToggleCardLang('${_esc(item.id)}')" title="تبديل اللغة">${descObj.isEn ? 'عربي' : 'EN'}</button>
          </div>
          ${previewHtml}
        </div>
        <div class="sb-opentv-card-actions">
          <button type="button" class="ghost-btn" onclick="otvPageTogglePreview('${_esc(item.id)}')">${isOpen ? 'إخفاء' : 'معاينة'}</button>
          ${isSkillTpl ? '' : `<button type="button" class="ghost-btn" onclick="otvOpenAiEdit('${_esc(item.id)}')">تعديل ✨</button>`}
          <button type="button" class="ghost-btn" onclick="otvPageToWorkflow('${_esc(item.id)}')">Workflow</button>
          ${actionBtn}
        </div>
      </div>
    `;
  }).join('');
}

function otvPageSendToImage(id) {
  const item = _otvItems().find(x => x.id === id);
  if (!item) return;
  const prompt = ((item.prompts && item.prompts[0]) || item.subtitle || item.title || '').trim();
  if (typeof workflowSwitch === 'function') workflowSwitch('studio');
  setTimeout(() => {
    const inp = document.getElementById('is2PromptInput') || document.getElementById('imgStudioPrompt');
    if (inp) {
      inp.value = prompt;
      inp.dispatchEvent(new Event('input', { bubbles: true }));
      inp.focus();
    }
  }, 60);
  if (typeof phosToast === 'function') phosToast(`تم إرسال قالب الصورة إلى Images (${item.title})`);
}

async function otvPageCreate(id) {
  const engEl = document.getElementById('otvPageEngine');
  const eng = (engEl && engEl.value) || 'ltx';
  const fd = new URLSearchParams();
  fd.set('template_id', id);
  fd.set('engine', eng);
  let r;
  try {
    r = await (await fetch('/storyboard/opentv-create', { method: 'POST', body: fd })).json();
  } catch (e) { r = { ok: false, error: String(e) }; }
  if (!r || !r.ok) {
    if (typeof phosToast === 'function') phosToast((r && r.error) || 'تعذر إنشاء القصة المصورة.', { kind: 'danger' });
    return;
  }
  if (globalThis.SB) globalThis.SB.id = r.id;
  try { localStorage.setItem('phos_sb_open', r.id); } catch (e) {}
  if (typeof workflowSwitch === 'function') workflowSwitch('storyboard');
  if (typeof sbShow === 'function') sbShow('plan');
  if (typeof sbRenderPlan === 'function') sbRenderPlan(r.payload);
  if (typeof phosToast === 'function') phosToast('تم إنشاء القصة المصورة جاهزة للتشغيل.');
}

function otvPageToWorkflow(id) {
  const item = _otvItems().find(x => x.id === id);
  if (!item) return;
  const engEl = document.getElementById('otvPageEngine');
  const eng = (engEl && engEl.value) || 'ltx';
  const meta = OTV_META[item.id] || {};
  const prompts = (item.prompts || []).filter(p => String(p).trim());
  _wfCurrent = {
    id: '',
    name: item.title || item.id,
    description: meta.ar || item.subtitle || '',
    engine: eng,
    aspect: (meta.aspect || '').includes('16:9') ? '16:9' : '9:16',
    nodes: prompts.map((p, idx) => ({
      id: 'n_' + (idx + 1) + '_' + Date.now(),
      type: 'video',
      title: `لقطة ${idx + 1}`,
      prompt: p,
      duration_s: 5,
    })),
  };
  if (typeof workflowSwitch === 'function') workflowSwitch('workflows');
  if (typeof phosToast === 'function') phosToast('تم فتح القالب داخل صفحة Workflows للتعديل والحفظ.');
}

// ==================== NODE WORKFLOWS PAGE ====================
let _wfList = [];
let _wfCurrent = {
  id: '',
  name: 'Workflow جديد',
  description: '',
  engine: 'ltx',
  aspect: '9:16',
  nodes: [
    { id: 'n1', type: 'image', title: 'مشهد البداية (صورة)', prompt: 'Luxury product studio key visual, dramatic rim light, ultra crisp', duration_s: 5 },
    { id: 'n2', type: 'video', title: 'حركة اللقطة (فيديو)', prompt: 'Smooth cinematic push-in with subtle light shimmer and shallow depth of field', duration_s: 5 },
  ],
};

const WF_PRESETS = {
  ad: {
    name: 'إعلان منتج (3 عُقد)',
    description: 'خطاف 3 ثوانٍ ← استعراض المنتج ← لقطة ختامية',
    engine: 'ltx',
    aspect: '9:16',
    nodes: [
      { id: 'p1', type: 'image', title: 'صورة المنتج الرئيسية', prompt: 'Hero product on minimalist stone pedestal, soft golden studio rim light, 9:16 commercial photography', duration_s: 5 },
      { id: 'p2', type: 'video', title: 'لقطة ماكرو متحركة', prompt: 'Slow macro orbit around the product highlighting rich textures and glossy reflections', duration_s: 5 },
      { id: 'p3', type: 'video', title: 'لقطة الختام (CTA)', prompt: 'Clean wide studio shot with warm bokeh background and calm luxury finish', duration_s: 5 },
    ],
  },
  drama: {
    name: 'دراما قصيرة (4 عُقد)',
    description: 'خطاف بصري ← تصعيد ← مفاجأة ← قفلة مشوقة',
    engine: 'ltx',
    aspect: '9:16',
    nodes: [
      { id: 'd1', type: 'video', title: 'الخطاف (0-3 ثوانٍ)', prompt: 'Dramatic close-up in moody neon rain, startled eyes looking toward off-camera footsteps', duration_s: 5 },
      { id: 'd2', type: 'video', title: 'تصعيد المواجهة', prompt: 'Medium tracking shot as the protagonist steps into the spotlight, tense atmosphere', duration_s: 5 },
      { id: 'd3', type: 'video', title: 'لحظة الكشف', prompt: 'Sharp push-in reveal showing a mysterious object in hand, dramatic lighting shift', duration_s: 5 },
      { id: 'd4', type: 'video', title: 'نهاية مشوقة', prompt: 'Slow pull-back silhouette at the doorway as rain pours outside', duration_s: 5 },
    ],
  },
  mv: {
    name: 'فيديو كليب (3 عُقد)',
    description: 'افتتاحية ← لقطة إيقاعية ← ختام موسيقي',
    engine: 'ltx',
    aspect: '16:9',
    nodes: [
      { id: 'm1', type: 'audio', title: 'المسار الصوتي / الأغنية', prompt: 'arabmaqamrock, modern Arabic fusion, studio quality, expressive vocals', duration_s: 5 },
      { id: 'm2', type: 'video', title: 'افتتاحية بصرية', prompt: 'Atmospheric wide shot at dusk with warm amber stage lights and drifting haze', duration_s: 5 },
      { id: 'm3', type: 'video', title: 'ذروة الكورس', prompt: 'Dynamic handheld camera circling the performer under dramatic backlighting', duration_s: 5 },
    ],
  },
};

async function workflowsPageEnter() {
  const cur = _resolvePreferredVideoEngine();
  if (!_wfCurrent.id) _wfCurrent.engine = (cur === 'h3' ? 'h3' : 'ltx');
  try {
    const r = await (await fetch('/workflows/list')).json();
    if (r && r.ok) _wfList = r.workflows || [];
  } catch (e) {}
  wfRenderAll();
}

function wfNew() {
  _wfCurrent = {
    id: '',
    name: 'Workflow جديد',
    description: '',
    engine: 'ltx',
    aspect: '9:16',
    nodes: [{ id: 'n_' + Date.now(), type: 'video', title: 'فكرة / لقطة 1', prompt: '', duration_s: 5 }],
  };
  wfRenderAll();
}

function wfLoadPreset(key) {
  const p = WF_PRESETS[key];
  if (!p) return;
  _wfCurrent = JSON.parse(JSON.stringify(p));
  _wfCurrent.id = '';
  wfRenderAll();
}

function wfSelectSaved(id) {
  const found = _wfList.find(x => x.id === id);
  if (!found) return;
  _wfCurrent = JSON.parse(JSON.stringify(found));
  wfRenderAll();
}

function wfAddNode(type) {
  const labels = { prompt: 'عقدة فكرة', image: 'عقدة صورة (FLUX 3 Q4)', video: 'عقدة فيديو', audio: 'عقدة صوت (YuE2)' };
  _wfCurrent.nodes.push({
    id: 'n_' + Date.now() + '_' + Math.random().toString(36).slice(2, 5),
    type: type || 'video',
    title: `${labels[type] || 'عقدة'} ${_wfCurrent.nodes.length + 1}`,
    prompt: '',
    duration_s: 5,
  });
  wfRenderCanvas();
}

function wfUpdateNode(idx, field, val) {
  if (!_wfCurrent.nodes[idx]) return;
  _wfCurrent.nodes[idx][field] = field === 'duration_s' ? Number(val) || 5 : val;
}

function wfMoveNode(idx, dir) {
  const to = idx + dir;
  if (to < 0 || to >= _wfCurrent.nodes.length) return;
  const [item] = _wfCurrent.nodes.splice(idx, 1);
  _wfCurrent.nodes.splice(to, 0, item);
  wfRenderCanvas();
}

function wfDeleteNode(idx) {
  _wfCurrent.nodes.splice(idx, 1);
  wfRenderCanvas();
}

function wfSendNodeToTab(idx) {
  const n = _wfCurrent.nodes[idx];
  if (!n) return;
  const prompt = (n.prompt || '').trim();
  if (n.type === 'image') {
    if (typeof workflowSwitch === 'function') workflowSwitch('studio');
    const el = document.getElementById('is2Prompt') || document.getElementById('studioPrompt');
    if (el && prompt) el.value = prompt;
  } else if (n.type === 'audio') {
    if (typeof workflowSwitch === 'function') workflowSwitch('audio');
    const el = document.getElementById('musicLyrics') || document.getElementById('audioPrompt');
    if (el && prompt) el.value = prompt;
  } else {
    if (typeof workflowSwitch === 'function') workflowSwitch('manual');
    const el = document.getElementById('promptInput') || document.querySelector('#genForm textarea');
    if (el && prompt) el.value = prompt;
  }
  if (typeof phosToast === 'function') phosToast('تم إرسال وصف العقدة إلى التبويب المناسب.');
}

function _wfSyncHeaderFields() {
  const nameEl = document.getElementById('wfName');
  const descEl = document.getElementById('wfDesc');
  const engEl = document.getElementById('wfEngine');
  const aspEl = document.getElementById('wfAspect');
  if (nameEl) _wfCurrent.name = nameEl.value;
  if (descEl) _wfCurrent.description = descEl.value;
  if (engEl) _wfCurrent.engine = engEl.value;
  if (aspEl) _wfCurrent.aspect = aspEl.value;
}

async function wfSave() {
  _wfSyncHeaderFields();
  if (!(_wfCurrent.name || '').trim()) {
    if (typeof phosToast === 'function') phosToast('اكتب اسماً للـ Workflow أولاً.', { kind: 'danger' });
    return;
  }
  try {
    const r = await (await fetch('/workflows/save', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(_wfCurrent),
    })).json();
    if (r && r.ok) {
      _wfCurrent = r.workflow;
      _wfList = r.workflows || _wfList;
      wfRenderSidebar();
      if (typeof phosToast === 'function') phosToast(`تم حفظ Workflow: ${_wfCurrent.name}`);
    } else if (typeof phosToast === 'function') {
      phosToast((r && r.error) || 'فشل الحفظ.', { kind: 'danger' });
    }
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  }
}

async function wfDeleteSaved(id, ev) {
  if (ev) ev.stopPropagation();
  const fd = new URLSearchParams();
  fd.set('id', id);
  try {
    const r = await (await fetch('/workflows/delete', { method: 'POST', body: fd })).json();
    if (r && r.ok) {
      _wfList = r.workflows || [];
      if (_wfCurrent.id === id) _wfCurrent.id = '';
      wfRenderSidebar();
    }
  } catch (e) {}
}

async function wfRunToStoryboard() {
  _wfSyncHeaderFields();
  try {
    const r = await (await fetch('/workflows/to-storyboard', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(_wfCurrent),
    })).json();
    if (!r || !r.ok) {
      if (typeof phosToast === 'function') phosToast((r && r.error) || 'تعذر تشغيل الـ Workflow.', { kind: 'danger' });
      return;
    }
    if (globalThis.SB) globalThis.SB.id = r.id;
    try { localStorage.setItem('phos_sb_open', r.id); } catch (e) {}
    if (typeof workflowSwitch === 'function') workflowSwitch('storyboard');
    if (typeof sbShow === 'function') sbShow('plan');
    if (typeof sbRenderPlan === 'function') sbRenderPlan(r.payload);
    if (typeof phosToast === 'function') phosToast('تم تحويل الـ Workflow إلى قصة مصورة جاهزة للتشغيل.');
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  }
}

function wfRenderSidebar() {
  const box = document.getElementById('wfSavedList');
  if (!box) return;
  if (!_wfList.length) {
    box.innerHTML = '<div style="font-size:12px;opacity:.6;padding:6px 0">لا توجد Workflows محفوظة بعد.</div>';
    return;
  }
  box.innerHTML = _wfList.map(w => `
    <div class="wf-saved-item ${w.id === _wfCurrent.id ? 'active' : ''}" onclick="wfSelectSaved('${_esc(w.id)}')">
      <div>
        <div class="wf-saved-name">${_esc(w.name)}</div>
        <div class="wf-saved-meta">${(w.nodes || []).length} عُقد · ${_esc((w.engine || 'ltx').toUpperCase())}</div>
      </div>
      <button type="button" class="ghost-btn wf-del-btn" title="حذف" onclick="wfDeleteSaved('${_esc(w.id)}', event)">×</button>
    </div>
  `).join('');
}

function wfRenderCanvas() {
  const canvas = document.getElementById('wfCanvas');
  if (!canvas) return;
  if (!_wfCurrent.nodes.length) {
    canvas.innerHTML = '<div style="opacity:.65;padding:30px;text-align:center">لا توجد عُقد. أضف عقدة من الأسفل للبدء.</div>';
    return;
  }
  canvas.innerHTML = _wfCurrent.nodes.map((n, i) => `
    <div class="wf-node-wrap">
      <div class="wf-node wf-node-${_esc(n.type || 'video')}">
        <div class="wf-node-head">
          <span class="wf-node-index">#${i + 1}</span>
          <select class="sb-input wf-node-type" onchange="wfUpdateNode(${i}, 'type', this.value); wfRenderCanvas()">
            <option value="prompt" ${n.type === 'prompt' ? 'selected' : ''}>فكرة / نص (Prompt)</option>
            <option value="image" ${n.type === 'image' ? 'selected' : ''}>صورة (FLUX 3 Q4)</option>
            <option value="video" ${n.type === 'video' ? 'selected' : ''}>فيديو (LTX-2.5 / H3)</option>
            <option value="audio" ${n.type === 'audio' ? 'selected' : ''}>صوت / موسيقى (YuE2)</option>
          </select>
          <input type="text" class="sb-input wf-node-title" value="${_esc(n.title || '')}" placeholder="عنوان العقدة" oninput="wfUpdateNode(${i}, 'title', this.value)">
          <select class="sb-input wf-node-dur" onchange="wfUpdateNode(${i}, 'duration_s', this.value)">
            <option value="5" ${Number(n.duration_s || 5) === 5 ? 'selected' : ''}>5s</option>
            <option value="10" ${Number(n.duration_s) === 10 ? 'selected' : ''}>10s</option>
          </select>
        </div>
        <textarea class="composer-prompt wf-node-prompt" rows="3" placeholder="اكتب وصف هذه العقدة (Prompt)..." oninput="wfUpdateNode(${i}, 'prompt', this.value)">${_esc(n.prompt || '')}</textarea>
        <div class="wf-node-actions">
          <button type="button" class="ghost-btn" onclick="wfEnhanceNode(${i}, this)">✨ Enhance / ترجمة</button>
          <button type="button" class="ghost-btn" onclick="wfMoveNode(${i}, -1)" ${i === 0 ? 'disabled' : ''}>↑</button>
          <button type="button" class="ghost-btn" onclick="wfMoveNode(${i}, 1)" ${i === _wfCurrent.nodes.length - 1 ? 'disabled' : ''}>↓</button>
          <button type="button" class="ghost-btn" onclick="wfSendNodeToTab(${i})">إرسال للتبويب</button>
          <button type="button" class="ghost-btn" onclick="wfDeleteNode(${i})">حذف</button>
        </div>
      </div>
      ${i < _wfCurrent.nodes.length - 1 ? '<div class="wf-connector">↓</div>' : ''}
    </div>
  `).join('');
}

function wfRenderAll() {
  const nameEl = document.getElementById('wfName');
  const descEl = document.getElementById('wfDesc');
  const engEl = document.getElementById('wfEngine');
  const aspEl = document.getElementById('wfAspect');
  if (nameEl) nameEl.value = _wfCurrent.name || '';
  if (descEl) descEl.value = _wfCurrent.description || '';
  if (engEl) engEl.value = _wfCurrent.engine || 'ltx';
  if (aspEl) aspEl.value = _wfCurrent.aspect || '9:16';
  wfRenderSidebar();
  wfRenderCanvas();
}

function otvToggleFit(id, btn) {
  const box = document.getElementById('otvMedia_' + id);
  if (!box) return;
  const cover = box.classList.toggle('is-cover');
  if (btn) btn.textContent = cover ? 'كامل' : 'ملء';
}

function otvOpenMediaModal(id) {
  const item = _otvItems().find(x => x.id === id);
  const meta = OTV_META[id] || {};
  const poster = meta.poster || (item && item._poster) || '';
  const videoSrc = meta.video ? `/storyboard/opentv-media?file=${encodeURIComponent(meta.video)}` : ((item && item._videoUrl) || '');
  const posterSrc = poster ? `/storyboard/opentv-media?file=${encodeURIComponent(poster)}` : ((item && item._posterUrl) || '');
  const modal = document.getElementById('otvMediaModal');
  const title = document.getElementById('otvMediaModalTitle');
  const body = document.getElementById('otvMediaModalBody');
  if (!modal || !body) return;
  if (title) title.textContent = (item && item.title) || id;
  if (videoSrc) {
    body.innerHTML = `<video src="${_esc(videoSrc)}" controls autoplay loop playsinline></video>`;
  } else if (posterSrc) {
    body.innerHTML = `<img src="${_esc(posterSrc)}" alt="${_esc((item && item.title) || id)}">`;
  }
  modal.hidden = false;
}

function otvCloseMediaModal() {
  const modal = document.getElementById('otvMediaModal');
  const body = document.getElementById('otvMediaModalBody');
  if (body) body.innerHTML = '';
  if (modal) modal.hidden = true;
}

// ==================== UNIVERSAL ENHANCE & AI TEMPLATE EDIT ====================
async function phosEnhanceEl(targetId, mode, btn) {
  const el = document.getElementById(targetId);
  if (!el) return;
  const text = (el.value || '').trim();
  if (!text) {
    if (typeof phosToast === 'function') phosToast('اكتب وصفاً أولاً (بالعربي أو الإنجليزي).');
    return;
  }
  const orig = btn ? btn.textContent : '';
  if (btn) { btn.disabled = true; btn.textContent = 'جاري التحسين...'; }
  try {
    const fd = new URLSearchParams();
    fd.set('prompt', text);
    fd.set('mode', mode || 't2v');
    fd.set('translate', '1');
    const r = await (await fetch('/prompt/enhance', { method: 'POST', body: fd })).json();
    if (r && r.enhanced) {
      el.value = r.enhanced;
      el.dispatchEvent(new Event('input', { bubbles: true }));
      if (typeof phosToast === 'function') phosToast('تم تحسين وترجمة الوصف بنجاح ✨');
    } else if (typeof phosToast === 'function') {
      phosToast((r && r.error) || 'تعذر تحسين الوصف.', { kind: 'danger', duration: 6000 });
    }
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = orig; }
  }
}

async function wfEnhanceNode(idx, btn) {
  const n = _wfCurrent.nodes[idx];
  if (!n || !(n.prompt || '').trim()) {
    if (typeof phosToast === 'function') phosToast('اكتب وصفاً داخل العقدة أولاً.');
    return;
  }
  const orig = btn ? btn.textContent : '';
  if (btn) { btn.disabled = true; btn.textContent = 'جاري التحسين...'; }
  try {
    const fd = new URLSearchParams();
    fd.set('prompt', n.prompt);
    fd.set('mode', 't2v');
    fd.set('translate', '1');
    const r = await (await fetch('/prompt/enhance', { method: 'POST', body: fd })).json();
    if (r && r.enhanced) {
      n.prompt = r.enhanced;
      wfRenderCanvas();
      if (typeof phosToast === 'function') phosToast('تم تحسين وترجمة العقدة ✨');
    } else if (typeof phosToast === 'function') {
      phosToast((r && r.error) || 'تعذر التحسين.', { kind: 'danger', duration: 6000 });
    }
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = orig; }
  }
}

async function wfAiRewriteAll(btn) {
  const inst = (document.getElementById('wfAiInstruct') || {}).value || '';
  if (!inst.trim()) {
    if (typeof phosToast === 'function') phosToast('اكتب التعديل المطلوب أولاً.');
    return;
  }
  const shots = _wfCurrent.nodes.map(n => n.prompt || n.title || '');
  const orig = btn ? btn.textContent : '';
  if (btn) { btn.disabled = true; btn.textContent = 'جاري التعديل...'; }
  try {
    const r = await (await fetch('/prompt/rewrite-shots', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ instruction: inst, shots, aspect: _wfCurrent.aspect || '9:16' }),
    })).json();
    if (r && r.ok && Array.isArray(r.shots)) {
      r.shots.forEach((s, i) => { if (_wfCurrent.nodes[i]) _wfCurrent.nodes[i].prompt = s; });
      wfRenderCanvas();
      if (typeof phosToast === 'function') phosToast('تم تعديل جميع العُقد بالذكاء الاصطناعي ✨');
    } else if (typeof phosToast === 'function') {
      phosToast((r && r.error) || 'تعذر التعديل.', { kind: 'danger', duration: 6000 });
    }
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = orig; }
  }
}

let _otvAiTargetId = '';
let _otvAiRefPath = '';

async function otvUploadRef(input) {
  const file = input && input.files && input.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = async () => {
    try {
      const r = await (await fetch('/storyboard/opentv-upload-ref', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ filename: file.name, data_url: reader.result }),
      })).json();
      if (r && r.ok) {
        _otvAiRefPath = r.path;
        const th = document.getElementById('otvAiRefThumb');
        const nm = document.getElementById('otvAiRefName');
        const cl = document.getElementById('otvAiRefClear');
        if (th) { th.src = String(reader.result); th.hidden = false; }
        if (nm) nm.textContent = file.name;
        if (cl) cl.hidden = false;
        if (typeof phosToast === 'function') phosToast('تم إرفاق الصورة المرجعية بنجاح.');
      } else if (typeof phosToast === 'function') {
        phosToast((r && r.error) || 'تعذر رفع الصورة.', { kind: 'danger' });
      }
    } catch (e) {
      if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
    }
  };
  reader.readAsDataURL(file);
}

function otvClearRef() {
  _otvAiRefPath = '';
  const f = document.getElementById('otvAiRefFile');
  const th = document.getElementById('otvAiRefThumb');
  const nm = document.getElementById('otvAiRefName');
  const cl = document.getElementById('otvAiRefClear');
  if (f) f.value = '';
  if (th) { th.src = ''; th.hidden = true; }
  if (nm) nm.textContent = '';
  if (cl) cl.hidden = true;
}

function otvOpenAiEdit(id) {
  _otvAiTargetId = id;
  otvClearRef();
  const item = _otvItems().find(x => x.id === id);
  const modal = document.getElementById('otvAiModal');
  const title = document.getElementById('otvAiModalTitle');
  const box = document.getElementById('otvAiInstruct');
  if (title) {
    title.textContent = item && item._cat === 'skills'
      ? `تطبيق مهارة الإخراج (${item.title}) على فكرتك وصورتك`
      : `تخصيص القالب بالصور والفكرة: ${(item && item.title) || id}`;
  }
  if (box) box.value = '';
  const aspEl = document.getElementById('otvAiAspect');
  if (aspEl && item) {
    const defA = String(item.aspect_ratio || ((OTV_META[item.id] || {}).aspect || '')).includes('16:9') ? '16:9' : '9:16';
    aspEl.value = defA;
  }
  const chEl = document.getElementById('otvAiChar');
  if (chEl) {
    const chars = (globalThis._manualCharacters || []);
    chEl.innerHTML = '<option value="">بدون شخصية مدرّبة (استخدام الصورة أو الوصف)</option>'
      + chars.map(c => `<option value="${_esc(c.id || c.name)}">${_esc(c.name || c.id)}</option>`).join('');
  }
  if (modal) modal.hidden = false;
  if (box) box.focus();
}

function otvCloseAiEdit() {
  const modal = document.getElementById('otvAiModal');
  if (modal) modal.hidden = true;
}

async function otvRunAiEdit(dest, btn) {
  const item = _otvItems().find(x => x.id === _otvAiTargetId);
  if (!item) return;
  const inst = (document.getElementById('otvAiInstruct') || {}).value || '';
  if (!inst.trim() && !_otvAiRefPath) {
    if (typeof phosToast === 'function') phosToast('اكتب فكرة/تعديلاً أو ارفع صورة مرجعية أولاً.');
    return;
  }
  const shots = (item.prompts || []).filter(p => String(p).trim());
  const orig = btn ? btn.textContent : '';
  if (btn) { btn.disabled = true; btn.textContent = 'جاري التجهيز...'; }
  const aspEl = document.getElementById('otvAiAspect');
  const chosenAspect = (aspEl && aspEl.value) || '9:16';
  try {
    const engEl = document.getElementById('otvPageEngine');
    const eng = (engEl && engEl.value) || 'ltx';
    let finalShots = shots;
    if (inst.trim() || item._cat === 'skills') {
      const r = await (await fetch('/prompt/rewrite-shots', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          instruction: inst,
          shots,
          aspect: chosenAspect,
          skill_id: item._cat === 'skills' ? item.id : '',
          has_ref: !!_otvAiRefPath,
          engine: eng,
        }),
      })).json();
      if (!r || !r.ok || !Array.isArray(r.shots)) {
        if (typeof phosToast === 'function') phosToast((r && r.error) || 'تعذر تعديل القالب.', { kind: 'danger', duration: 6000 });
        return;
      }
      finalShots = r.shots;
    }
    const refPath = _otvAiRefPath;
    const charEl = document.getElementById('otvAiChar');
    const chosenChar = (charEl && charEl.value) || '';
    otvCloseAiEdit();
    if (dest === 'storyboard') {
      const wfRes = await (await fetch('/workflows/to-storyboard', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: `${item.title || item.id} (معدّل)`,
          description: inst || item.title,
          engine: eng,
          aspect: chosenAspect,
          ref_image: refPath,
          character_id: chosenChar,
          nodes: finalShots.map((p, idx) => ({ prompt: p, duration_s: 5, title: `لقطة ${idx + 1}` })),
        }),
      })).json();
      if (wfRes && wfRes.ok) {
        if (globalThis.SB) globalThis.SB.id = wfRes.id;
        try { localStorage.setItem('phos_sb_open', wfRes.id); } catch (e) {}
        if (typeof workflowSwitch === 'function') workflowSwitch('storyboard');
        if (typeof sbShow === 'function') sbShow('plan');
        if (typeof sbRenderPlan === 'function') sbRenderPlan(wfRes.payload);
        if (typeof phosToast === 'function') phosToast('تم تجهيز القصة المصورة بصورتك وفكرتك ✨');
      }
    } else {
      _wfCurrent = {
        id: '',
        name: `${item.title || item.id} (معدّل)`,
        description: inst || item.title,
        engine: eng,
        aspect: chosenAspect,
        nodes: finalShots.map((p, idx) => ({
          id: 'n_' + (idx + 1) + '_' + Date.now(),
          type: 'video',
          title: `لقطة ${idx + 1}`,
          prompt: p,
          duration_s: 5,
        })),
      };
      if (typeof workflowSwitch === 'function') workflowSwitch('workflows');
      if (typeof phosToast === 'function') phosToast('تم فتح القالب في Workflows ✨');
    }
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = orig; }
  }
}

// ==================== FREE FFMPEG COLOR GRADE & LUT ====================
let _fgPreset = 'teal_orange';
let _fgCubeB64 = '';

async function freeGradeOpen() {
  const modal = document.getElementById('freeGradeModal');
  const sel = document.getElementById('freeGradeVideoSel');
  const resBox = document.getElementById('freeGradeResult');
  if (!modal || !sel) return;
  if (resBox) { resBox.hidden = true; resBox.innerHTML = ''; }
  sel.innerHTML = '<option value="">جاري جلب الفيديوهات...</option>';
  modal.hidden = false;
  try {
    const r = await (await fetch('/editor/free-grade-videos')).json();
    const vids = (r && r.videos) || [];
    if (!vids.length) {
      sel.innerHTML = '<option value="">لا توجد مقاطع mp4 في المخرجات بعد</option>';
    } else {
      sel.innerHTML = vids.map(v => `<option value="${_esc(v.path)}">${_esc(v.name)}</option>`).join('');
    }
  } catch (e) {
    sel.innerHTML = '<option value="">تعذر تحميل القائمة</option>';
  }
}

function freeGradeClose() {
  const modal = document.getElementById('freeGradeModal');
  if (modal) modal.hidden = true;
}

function freeGradePick(preset) {
  _fgPreset = preset;
  document.querySelectorAll('#freeGradePresets .pill-btn').forEach(b => {
    b.classList.toggle('active', b.dataset.fg === preset);
  });
}

function freeGradeCubePicked(input) {
  const file = input && input.files && input.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    _fgCubeB64 = String(reader.result || '');
    freeGradePick('cube');
    const nm = document.getElementById('freeGradeCubeName');
    if (nm) nm.textContent = `ملف LUT المرفق: ${file.name}`;
  };
  reader.readAsDataURL(file);
}

async function freeGradeApply(btn) {
  const sel = document.getElementById('freeGradeVideoSel');
  const vpath = sel ? sel.value : '';
  if (!vpath) {
    if (typeof phosToast === 'function') phosToast('اختر فيديو أولاً.', { kind: 'danger' });
    return;
  }
  if (_fgPreset === 'cube' && !_fgCubeB64) {
    if (typeof phosToast === 'function') phosToast('ارفع ملف .cube LUT أولاً.', { kind: 'danger' });
    return;
  }
  const orig = btn ? btn.textContent : '';
  if (btn) { btn.disabled = true; btn.textContent = 'جاري التلوين...'; }
  try {
    const r = await (await fetch('/editor/free-grade', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ video_path: vpath, preset: _fgPreset, cube_b64: _fgCubeB64 }),
    })).json();
    if (!r || !r.ok) {
      if (typeof phosToast === 'function') phosToast((r && r.error) || 'فشل التلوين.', { kind: 'danger' });
      return;
    }
    const resBox = document.getElementById('freeGradeResult');
    if (resBox) {
      resBox.hidden = false;
      resBox.innerHTML = `<div style="font-size:12px;margin-bottom:4px">تم الحفظ في المخرجات: <b>${_esc(r.name)}</b></div><video src="${_esc(r.url)}" controls autoplay loop playsinline style="width:100%;max-height:240px;border-radius:8px;background:#000"></video>`;
    }
    if (typeof phosToast === 'function') phosToast(`تم التلوين وحفظ ${r.name} 🎨`);
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = orig; }
  }
}

function phosCopyLogs() {
  const el = document.getElementById('log');
  const txt = (el && el.textContent) || '';
  if (!txt.trim()) return;
  const done = () => { if (typeof phosToast === 'function') phosToast('تم نسخ السجل إلى الحافظة 📋'); };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(done).catch(() => {
      const ta = document.createElement('textarea');
      ta.value = txt;
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); } catch (e) {}
      ta.remove();
      done();
    });
  } else {
    const ta = document.createElement('textarea');
    ta.value = txt;
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    ta.remove();
    done();
  }
}

// ==================== H3 REF2VA (MLX-SERVE 4-BIT) ====================
let _h3r2vImages = [];
let _h3r2vVideoB64 = '';
let _h3r2vPollTimer = null;

async function h3r2vPageEnter() {
  await h3r2vRefreshStatus();
}

async function h3r2vRefreshStatus() {
  const badge = document.getElementById('h3r2vStatusBadge');
  const out = document.getElementById('h3r2vOutBox');
  const btn = document.getElementById('h3r2vGenBtn');
  try {
    const r = await (await fetch('/h3ref2va/status')).json();
    if (!r || !r.ok) return;
    const st = r.state || {};
    if (badge) {
      badge.textContent = st.running
        ? (st.phase === 'generating' ? 'جاري التوليد بـ H3 Ref2VA...' : 'جاري تشغيل المحرك...')
        : (r.ready ? 'جاهز ✓' : r.message);
    }
    if (btn) btn.disabled = !!st.running || !r.ready;
    if (st.phase === 'done' && st.output_url && out) {
      out.hidden = false;
      out.innerHTML = `<div style="font-size:12px;margin-bottom:6px">تم التوليد وحفظه في المخرجات: <b>${_esc(st.output_name || '')}</b></div><video src="${_esc(st.output_url)}" controls autoplay loop playsinline style="width:100%;max-height:420px;border-radius:10px;background:#000"></video>`;
    } else if (st.phase === 'error' && st.error && out) {
      out.hidden = false;
      out.innerHTML = `<div style="color:#ff6b6b;font-size:12.5px">خطأ: ${_esc(st.error)}</div>`;
    }
    if (!st.running && _h3r2vPollTimer) {
      clearInterval(_h3r2vPollTimer);
      _h3r2vPollTimer = null;
    }
  } catch (e) {}
}

function h3r2vAddImages(input) {
  const files = Array.from((input && input.files) || []);
  files.slice(0, 9 - _h3r2vImages.length).forEach(f => {
    const rd = new FileReader();
    rd.onload = () => {
      _h3r2vImages.push({ name: f.name, dataUrl: String(rd.result || '') });
      h3r2vRenderRefs();
    };
    rd.readAsDataURL(f);
  });
  if (input) input.value = '';
}

function h3r2vSetVideo(input) {
  const f = input && input.files && input.files[0];
  if (!f) return;
  const rd = new FileReader();
  rd.onload = () => {
    _h3r2vVideoB64 = String(rd.result || '');
    const nm = document.getElementById('h3r2vVidName');
    if (nm) nm.textContent = `🎬 ${f.name}`;
  };
  rd.readAsDataURL(f);
  if (input) input.value = '';
}

function h3r2vClearRefs() {
  _h3r2vImages = [];
  _h3r2vVideoB64 = '';
  const nm = document.getElementById('h3r2vVidName');
  if (nm) nm.textContent = '';
  h3r2vRenderRefs();
}

function h3r2vRenderRefs() {
  const strip = document.getElementById('h3r2vImgStrip');
  if (!strip) return;
  strip.innerHTML = _h3r2vImages.map((im, i) => `
    <div style="display:flex;flex-direction:column;align-items:center;gap:3px;padding:4px;border:1px solid rgba(255,255,255,.15);border-radius:8px">
      <img src="${_esc(im.dataUrl)}" style="width:64px;height:64px;object-fit:cover;border-radius:6px">
      <button type="button" class="ghost-btn" style="padding:1px 6px;font-size:10px;width:auto" onclick="const p=document.getElementById('h3r2vPrompt');if(p){p.value=(p.value?p.value+' ':'')+'<Picture ${i+1}>';p.focus();}">&lt;Picture ${i + 1}&gt;</button>
    </div>
  `).join('');
}

async function h3r2vGenerate(btn) {
  const prompt = (document.getElementById('h3r2vPrompt') || {}).value || '';
  if (!prompt.trim()) {
    if (typeof phosToast === 'function') phosToast('اكتب وصف الفيديو أولاً.', { kind: 'danger' });
    return;
  }
  const body = {
    prompt: prompt.trim(),
    aspect: (document.getElementById('h3r2vAspect') || {}).value || '9:16',
    frames: Number((document.getElementById('h3r2vFrames') || {}).value || 73),
    steps: Number((document.getElementById('h3r2vSteps') || {}).value || 6),
    ref_images: _h3r2vImages.map(x => x.dataUrl),
    ref_video_b64: _h3r2vVideoB64,
  };
  try {
    const r = await (await fetch('/h3ref2va/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    })).json();
    if (!r || !r.ok) {
      if (typeof phosToast === 'function') phosToast((r && r.error) || 'تعذر بدء التوليد.', { kind: 'danger' });
      return;
    }
    if (typeof phosToast === 'function') phosToast('بدأ توليد الفيديو على HyperFlow H3 Ref2VA ▶');
    if (_h3r2vPollTimer) clearInterval(_h3r2vPollTimer);
    _h3r2vPollTimer = setInterval(h3r2vRefreshStatus, 2500);
    h3r2vRefreshStatus();
  } catch (e) {
    if (typeof phosToast === 'function') phosToast(String(e), { kind: 'danger' });
  }
}

Object.assign(globalThis, {
  h3r2vPageEnter, h3r2vAddImages, h3r2vSetVideo, h3r2vClearRefs, h3r2vGenerate,
  phosCopyLogs,
  freeGradeOpen, freeGradeClose, freeGradePick, freeGradeCubePicked, freeGradeApply,
  templatesPageEnter, otvPageRender, otvOnEngineChange, otvPageFilter, otvPageTogglePreview, otvToggleCardLang, otvPageCreate, otvPageSendToImage, otvPageToWorkflow,
  otvToggleFit, otvOpenMediaModal, otvCloseMediaModal,
  otvUploadRef, otvClearRef, otvOpenAiEdit, otvCloseAiEdit, otvRunAiEdit,
  phosEnhanceEl, wfEnhanceNode, wfAiRewriteAll,
  workflowsPageEnter, wfNew, wfLoadPreset, wfSelectSaved, wfAddNode, wfUpdateNode,
  wfMoveNode, wfDeleteNode, wfSendNodeToTab, wfSave, wfDeleteSaved, wfRunToStoryboard,
});
