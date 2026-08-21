/**
 * SocialPlanner — Martin Vision Client Application
 * Apple-style minimalist UI & storytelling engine
 */

class SocialPlannerApp {
  constructor() {
    this.posts = [];
    this.formulas = [];
    this.brandKnowledge = {};
    this.hooksVault = {};
    this.currentBrandFile = 'identity';
    this.activeFilter = 'all';

    this.initElements();
    this.initEventListeners();
    this.loadTheme();
    this.fetchInitialData();
  }

  initElements() {
    this.themeToggleBtn = document.getElementById('theme-toggle-btn');
    this.themeIconMoon = document.getElementById('theme-icon-moon');
    this.themeIconSun = document.getElementById('theme-icon-sun');

    this.navItems = document.querySelectorAll('.nav-item');
    this.tabPanes = document.querySelectorAll('.tab-pane');
    this.viewTitle = document.getElementById('view-title');
    this.viewSubtitle = document.getElementById('view-subtitle');

    // Post modal elements
    this.postModal = document.getElementById('post-modal');
    this.postForm = document.getElementById('post-form');
    this.postIdInput = document.getElementById('post-id');
    this.formTitle = document.getElementById('form-title');
    this.formCategory = document.getElementById('form-category');
    this.formFormulaId = document.getElementById('form-formula-id');
    this.formStatus = document.getElementById('form-status');
    this.formTargetDate = document.getElementById('form-target-date');
    this.formHook = document.getElementById('form-hook');
    this.formStoryBody = document.getElementById('form-story-body');
    this.formPhotoDesc = document.getElementById('form-photo-description');
    this.formWebCta = document.getElementById('form-web-cta');
    this.savePostBtn = document.getElementById('save-post-btn');
    this.deletePostBtn = document.getElementById('delete-post-btn');
    this.charCounter = document.getElementById('char-counter');

    // AI Studio elements
    this.aiPromptType = document.getElementById('ai-prompt-type');
    this.aiFormulaSelect = document.getElementById('ai-formula-select');
    this.aiTopicInput = document.getElementById('ai-topic-input');
    this.aiPhotoInput = document.getElementById('ai-photo-input');
    this.aiSinglePostOptions = document.getElementById('ai-single-post-options');
    this.generatePromptBtn = document.getElementById('generate-prompt-btn');
    this.promptOutputBox = document.getElementById('prompt-output-box');
    this.copyGeneratedPromptBtn = document.getElementById('copy-generated-prompt-btn');

    // Brand Brain elements
    this.brandFileTitle = document.getElementById('brand-file-title');
    this.brandFileEditor = document.getElementById('brand-file-editor');
    this.saveBrandFileBtn = document.getElementById('save-brand-file-btn');

    // Search and filters
    this.postsSearchInput = document.getElementById('posts-search-input');
  }

  initEventListeners() {
    // Theme toggle
    this.themeToggleBtn.addEventListener('click', () => this.toggleTheme());

    // Navigation
    this.navItems.forEach(item => {
      item.addEventListener('click', () => {
        const tab = item.getAttribute('data-tab');
        this.switchTab(tab);
      });
    });

    // New Post Buttons
    document.getElementById('new-post-btn').addEventListener('click', () => this.openPostModal());
    document.getElementById('quick-copy-system-prompt-btn').addEventListener('click', () => this.quickCopyMasterPrompt());

    // Post modal actions
    this.savePostBtn.addEventListener('click', () => this.saveCurrentPost());
    this.deletePostBtn.addEventListener('click', () => this.deleteCurrentPost());
    this.formStoryBody.addEventListener('input', () => this.updateCharCount());

    // Filters
    document.querySelectorAll('[data-filter]').forEach(btn => {
      btn.addEventListener('click', (e) => {
        document.querySelectorAll('[data-filter]').forEach(b => b.classList.remove('btn-primary', 'active-filter'));
        document.querySelectorAll('[data-filter]').forEach(b => b.classList.add('btn-secondary'));
        btn.classList.remove('btn-secondary');
        btn.classList.add('btn-primary', 'active-filter');
        this.activeFilter = btn.getAttribute('data-filter');
        this.renderPostsList();
      });
    });

    if (this.postsSearchInput) {
      this.postsSearchInput.addEventListener('input', () => this.renderPostsList());
    }

    // AI Studio
    this.aiPromptType.addEventListener('change', () => {
      const val = this.aiPromptType.value;
      this.aiSinglePostOptions.style.display = (val === 'single_post') ? 'block' : 'none';
    });

    this.generatePromptBtn.addEventListener('click', () => this.handleGeneratePrompt());
    this.copyGeneratedPromptBtn.addEventListener('click', () => {
      const text = this.promptOutputBox.innerText;
      if (text && text !== 'Klikněte na „Vygenerovat vyladěný prompt pro AI“...') {
        this.copyToClipboard(text, 'AI Prompt zkopírován do schránky!');
      }
    });

    // Brand Brain save
    this.saveBrandFileBtn.addEventListener('click', () => this.saveCurrentBrandFile());
  }

  // ================= THEME MANAGEMENT =================

  loadTheme() {
    const saved = localStorage.getItem('mv_theme') || 'dark';
    document.documentElement.setAttribute('data-theme', saved);
    this.updateThemeIcons(saved);
  }

  toggleTheme() {
    const current = document.documentElement.getAttribute('data-theme') || 'dark';
    const next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('mv_theme', next);
    this.updateThemeIcons(next);
  }

  updateThemeIcons(theme) {
    if (theme === 'dark') {
      this.themeIconMoon.style.display = 'block';
      this.themeIconSun.style.display = 'none';
    } else {
      this.themeIconMoon.style.display = 'none';
      this.themeIconSun.style.display = 'block';
    }
  }

  // ================= DATA FETCHING =================

  async fetchInitialData() {
    try {
      await Promise.all([
        this.fetchPosts(),
        this.fetchFormulas(),
        this.fetchBrandKnowledge(),
        this.fetchHooks()
      ]);
      this.renderDashboard();
    } catch (e) {
      console.error('Error loading initial data:', e);
      this.showToast('Chyba při načítání dat', 'danger');
    }
  }

  async fetchPosts() {
    const res = await fetch('/api/posts');
    this.posts = await res.json();
    document.getElementById('nav-posts-count').innerText = this.posts.length;
    this.renderPostsList();
    this.renderCalendar();
  }

  async fetchFormulas() {
    const res = await fetch('/api/formulas');
    this.formulas = await res.json();
    this.renderFormulas();
    this.populateFormulaSelects();
  }

  async fetchBrandKnowledge() {
    const res = await fetch('/api/brand');
    this.brandKnowledge = await res.json();
    this.loadBrandFile('identity');
  }

  async fetchHooks() {
    const res = await fetch('/api/hooks');
    this.hooksVault = await res.json();
    this.renderHooks();
  }

  // ================= TAB SWITCHING =================

  switchTab(tabId) {
    this.navItems.forEach(item => {
      item.classList.toggle('active', item.getAttribute('data-tab') === tabId);
    });

    this.tabPanes.forEach(pane => {
      pane.style.display = pane.id === `tab-${tabId}` ? 'block' : 'none';
    });

    const titles = {
      'dashboard': ['Přehled a Strategie', 'Příběhový vstup do Martin Vision & správa Threads obsahu'],
      'posts': ['Plánovač Příspěvků', 'Všechny příspěvky uložené v .md souborech s YAML hlavičkami'],
      'formulas': ['6 Příběhových Formulí', 'Ověřené formáty pro Martin Vision a Threads storytelling'],
      'hooks': ['Trezor Virálních Hooků', 'Ověřené úvodní věty pro okamžité zaujmutí čtenáře'],
      'ai-studio': ['AI Context Studio', 'Generátor vyladěných promptů pro ChatGPT / Claude / Gemini'],
      'brand-brain': ['Brand Brain & Soubory', 'Přímá správa a editace markdown souborů značky'],
      'calendar': ['Funnel & Časová osa', 'Přehled distribuce a rozvrhu příspěvků']
    };

    if (titles[tabId]) {
      this.viewTitle.innerText = titles[tabId][0];
      this.viewSubtitle.innerText = titles[tabId][1];
    }
  }

  // ================= DASHBOARD & STATS =================

  renderDashboard() {
    const total = this.posts.length;
    document.getElementById('stat-total-posts').innerText = total;

    const count70 = this.posts.filter(p => p.category === 'story_70').length;
    const count20 = this.posts.filter(p => p.category === 'knowhow_20').length;
    const count10 = this.posts.filter(p => p.category === 'promo_10').length;

    const pct70 = total > 0 ? Math.round((count70 / total) * 100) : 0;
    const pct20 = total > 0 ? Math.round((count20 / total) * 100) : 0;
    const pct10 = total > 0 ? Math.round((count10 / total) * 100) : 0;

    document.getElementById('stat-ratio-70').innerText = `${pct70}% (${count70})`;
    document.getElementById('stat-ratio-20').innerText = `${pct20}% (${count20})`;
    document.getElementById('stat-ratio-10').innerText = `${pct10}% (${count10})`;

    // Dashboard Recent Posts
    const recentContainer = document.getElementById('dashboard-recent-posts');
    recentContainer.innerHTML = '';
    const recent = this.posts.slice(0, 4);

    if (recent.length === 0) {
      recentContainer.innerHTML = '<p style="color:var(--text-muted); font-size:0.875rem;">Zatím nemáte žádné příspěvky. Klikněte na „Nový příspěvek“.</p>';
    } else {
      recent.forEach(p => {
        const item = document.createElement('div');
        item.className = 'post-card';
        item.style.padding = '14px';
        item.innerHTML = `
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:0.9rem;">${this.escapeHtml(p.title || 'Bez názvu')}</strong>
            ${this.renderCategoryBadge(p.category)}
          </div>
          <div style="font-size:0.8125rem; color:var(--text-secondary); line-height:1.4;">
            ${this.escapeHtml(p.hook || '')}
          </div>
        `;
        item.addEventListener('click', () => this.openPostModal(p.id));
        recentContainer.appendChild(item);
      });
    }

    // Dashboard Formulas list
    const formulasContainer = document.getElementById('dashboard-formulas-list');
    formulasContainer.innerHTML = '';
    this.formulas.forEach(f => {
      const item = document.createElement('div');
      item.style.padding = '12px 14px';
      item.style.borderRadius = 'var(--radius-md)';
      item.style.backgroundColor = 'var(--surface-muted)';
      item.style.display = 'flex';
      item.style.justifyContent = 'space-between';
      item.style.alignItems = 'center';
      item.style.cursor = 'pointer';
      item.innerHTML = `
        <div>
          <span style="font-weight:600; font-size:0.875rem; color:var(--text-primary);">${f.number}. ${this.escapeHtml(f.name)}</span>
          <p style="font-size:0.75rem; color:var(--text-secondary);">${this.escapeHtml(f.subtitle || '')}</p>
        </div>
        <button class="btn btn-primary btn-sm" style="font-size:0.75rem; padding:3px 8px;">Použít</button>
      `;
      item.addEventListener('click', () => this.openNewPostWithFormula(f.id));
      formulasContainer.appendChild(item);
    });
  }

  // ================= POSTS RENDERING =================

  renderPostsList() {
    const container = document.getElementById('posts-grid');
    if (!container) return;
    container.innerHTML = '';

    const searchTerm = (this.postsSearchInput ? this.postsSearchInput.value : '').toLowerCase();

    let filtered = this.posts.filter(p => {
      // Category / Status Filter
      if (this.activeFilter === 'story_70' && p.category !== 'story_70') return false;
      if (this.activeFilter === 'knowhow_20' && p.category !== 'knowhow_20') return false;
      if (this.activeFilter === 'promo_10' && p.category !== 'promo_10') return false;
      if (this.activeFilter === 'ready' && p.status !== 'ready') return false;

      // Search term
      if (searchTerm) {
        const matchTitle = (p.title || '').toLowerCase().includes(searchTerm);
        const matchHook = (p.hook || '').toLowerCase().includes(searchTerm);
        const matchBody = (p.story_body || '').toLowerCase().includes(searchTerm);
        if (!matchTitle && !matchHook && !matchBody) return false;
      }
      return true;
    });

    if (filtered.length === 0) {
      container.innerHTML = '<div style="grid-column: 1/-1; text-align:center; padding:40px; color:var(--text-muted);">Žádné příspěvky neodpovídají vybranému filtru.</div>';
      return;
    }

    filtered.forEach(p => {
      const card = document.createElement('div');
      card.className = 'post-card';
      const formula = this.formulas.find(f => f.id === p.formula_id);
      const formulaName = formula ? `${formula.number}. ${formula.name}` : (p.formula_id || 'Příběh');

      card.innerHTML = `
        <div class="post-card-header">
          <h4 class="post-card-title">${this.escapeHtml(p.title || 'Bez názvu')}</h4>
          ${this.renderCategoryBadge(p.category)}
        </div>
        ${p.hook ? `<div class="post-card-hook">${this.escapeHtml(p.hook)}</div>` : ''}
        <div style="font-size:0.875rem; color:var(--text-secondary); max-height:80px; overflow:hidden; text-overflow:ellipsis;">
          ${this.escapeHtml(p.story_body || '').replace(/\n/g, '<br>')}
        </div>
        <div class="post-card-footer">
          <span>📐 ${this.escapeHtml(formulaName)}</span>
          <div style="display:flex; align-items:center; gap:8px;">
            ${this.renderStatusBadge(p.status)}
            ${p.target_date ? `<span>📅 ${p.target_date}</span>` : ''}
          </div>
        </div>
      `;
      card.addEventListener('click', () => this.openPostModal(p.id));
      container.appendChild(card);
    });
  }

  renderCategoryBadge(category) {
    if (category === 'story_70') {
      return '<span class="badge-tag ratio-70">70 % Příběh</span>';
    } else if (category === 'knowhow_20') {
      return '<span class="badge-tag ratio-20">20 % Know-how</span>';
    } else if (category === 'promo_10') {
      return '<span class="badge-tag ratio-10">10 % Promo</span>';
    }
    return '<span class="badge-tag">Příspěvek</span>';
  }

  renderStatusBadge(status) {
    const map = {
      'draft': 'Koncept',
      'planned': 'Naplánováno',
      'ready': 'Připraveno',
      'published': 'Publikováno'
    };
    return `<span class="badge-tag status-${status || 'draft'}">${map[status] || status}</span>`;
  }

  // ================= FORMULAS RENDERING =================

  renderFormulas() {
    const container = document.getElementById('formulas-grid');
    if (!container) return;
    container.innerHTML = '';

    this.formulas.forEach(f => {
      const card = document.createElement('div');
      card.className = 'formula-card';
      const structItems = (f.structure || []).slice(0, 3).map(s => `<li>${this.escapeHtml(s)}</li>`).join('');

      card.innerHTML = `
        <span class="formula-card-num">Formule ${f.number}</span>
        <h3 class="formula-card-title">${this.escapeHtml(f.name)}</h3>
        <p class="formula-card-desc">${this.escapeHtml(f.subtitle || '')}</p>
        <ul style="font-size:0.8125rem; color:var(--text-secondary); padding-left:18px; line-height:1.5;">
          ${structItems}
        </ul>
        <div style="margin-top:auto; padding-top:12px; border-top:1px solid var(--border-subtle); display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:0.75rem; color:var(--primary); font-weight:600;">Ukázkový post →</span>
          <button class="btn btn-primary btn-sm">Vytvořit post</button>
        </div>
      `;
      card.addEventListener('click', () => this.openNewPostWithFormula(f.id));
      container.appendChild(card);
    });
  }

  populateFormulaSelects() {
    const selects = [this.formFormulaId, this.aiFormulaSelect];
    selects.forEach(sel => {
      if (!sel) return;
      sel.innerHTML = '';
      this.formulas.forEach(f => {
        const opt = document.createElement('option');
        opt.value = f.id;
        opt.textContent = `${f.number}. ${f.name}`;
        sel.appendChild(opt);
      });
    });
  }

  // ================= HOOKS VAULT RENDERING =================

  renderHooks() {
    const container = document.getElementById('hooks-rendered-content');
    if (!container) return;
    const body = this.hooksVault.content || '';
    
    // Parse markdown list sections
    const html = body
      .replace(/### (.*?)\n/g, '<h4 style="margin:20px 0 10px; font-weight:600; color:var(--primary);">$1</h4>')
      .replace(/## (.*?)\n/g, '<h3 style="margin:24px 0 12px; font-size:1.05rem; font-weight:700; border-bottom:1px solid var(--border-subtle); padding-bottom:6px;">$1</h3>')
      .replace(/(\d+\.\s*".*?")/g, (match) => {
        const clean = match.replace(/^\d+\.\s*"/, '').replace(/"$/, '');
        return `
          <div style="display:flex; justify-content:space-between; align-items:center; background-color:var(--surface-muted); padding:10px 14px; border-radius:var(--radius-md); margin-bottom:8px;">
            <span style="font-size:0.875rem; font-style:italic;">„${this.escapeHtml(clean)}“</span>
            <button class="btn btn-secondary btn-sm" onclick="app.useHookDirectly('${this.escapeJs(clean)}')">Použít</button>
          </div>
        `;
      });

    container.innerHTML = html;
  }

  useHookDirectly(hookText) {
    this.openPostModal();
    this.formHook.value = hookText;
    this.formTitle.value = hookText.substring(0, 30) + '...';
    this.showToast('Hook byl vložen do nového příspěvku!', 'success');
  }

  // ================= BRAND BRAIN (.MD EDITOR) =================

  loadBrandFile(fileStem) {
    this.currentBrandFile = fileStem;
    const data = this.brandKnowledge[fileStem] || {};
    this.brandFileTitle.innerText = `${fileStem}.md`;
    this.brandFileEditor.value = data.content || '';
  }

  async saveCurrentBrandFile() {
    const fileStem = this.currentBrandFile;
    const content = this.brandFileEditor.value;
    const meta = this.brandKnowledge[fileStem]?.meta || {};

    try {
      const res = await fetch(`/api/brand/${fileStem}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ metadata: meta, body: content })
      });
      if (res.ok) {
        this.brandKnowledge[fileStem].content = content;
        this.showToast(`Soubor ${fileStem}.md byl úspěšně uložen na disk!`, 'success');
      } else {
        this.showToast('Chyba při ukládání souboru', 'danger');
      }
    } catch (e) {
      console.error(e);
      this.showToast('Chyba při komunikaci se serverem', 'danger');
    }
  }

  // ================= POST MODAL CRUD =================

  openPostModal(postId = null) {
    this.postForm.reset();
    this.postIdInput.value = '';
    
    if (postId) {
      const post = this.posts.find(p => p.id === postId);
      if (post) {
        document.getElementById('modal-post-title').innerText = 'Upravit příspěvek';
        this.postIdInput.value = post.id;
        this.formTitle.value = post.title || '';
        this.formCategory.value = post.category || 'story_70';
        this.formFormulaId.value = post.formula_id || '';
        this.formStatus.value = post.status || 'draft';
        this.formTargetDate.value = post.target_date || '';
        this.formHook.value = post.hook || '';
        this.formStoryBody.value = post.story_body || '';
        this.formPhotoDesc.value = post.photo_description || '';
        this.formWebCta.value = post.web_cta || '';
        this.deletePostBtn.style.display = 'inline-flex';
      }
    } else {
      document.getElementById('modal-post-title').innerText = 'Nový Threads příspěvek';
      this.formFormulaId.value = this.formulas[0]?.id || '1_jedna_fotografie';
      this.formCategory.value = 'story_70';
      this.formWebCta.value = 'Některé z nich najdeš tady: martinvision.cz';
      this.deletePostBtn.style.display = 'none';
    }

    this.updateCharCount();
    this.postModal.classList.add('active');
  }

  openNewPostWithFormula(formulaId) {
    this.openPostModal();
    this.formFormulaId.value = formulaId;
    const formula = this.formulas.find(f => f.id === formulaId);
    if (formula && formula.hook_examples && formula.hook_examples[0]) {
      this.formHook.value = formula.hook_examples[0];
      this.formTitle.value = formula.name;
    }
  }

  closePostModal() {
    this.postModal.classList.remove('active');
  }

  updateCharCount() {
    const text = this.formStoryBody.value || '';
    const hook = this.formHook.value || '';
    const cta = this.formWebCta.value || '';
    const totalChars = text.length + hook.length + cta.length;
    this.charCounter.innerText = `${totalChars} znaků (Doporučeno: 300–800)`;
    if (totalChars > 10000) {
      this.charCounter.style.color = 'var(--danger)';
    } else {
      this.charCounter.style.color = 'var(--text-muted)';
    }
  }

  async saveCurrentPost() {
    const title = this.formTitle.value.trim();
    const hook = this.formHook.value.trim();
    if (!title || !hook) {
      this.showToast('Vyplňte prosím název i úvodní hook!', 'warning');
      return;
    }

    const postData = {
      id: this.postIdInput.value || undefined,
      title: title,
      formula_id: this.formFormulaId.value,
      category: this.formCategory.value,
      status: this.formStatus.value,
      target_date: this.formTargetDate.value || null,
      hook: hook,
      story_body: this.formStoryBody.value,
      photo_description: this.formPhotoDesc.value,
      web_cta: this.formWebCta.value,
      tags: []
    };

    try {
      const res = await fetch('/api/posts', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(postData)
      });
      if (res.ok) {
        await this.fetchPosts();
        this.renderDashboard();
        this.closePostModal();
        this.showToast('Příspěvek byl úspěšně uložen v .md souboru!', 'success');
      } else {
        this.showToast('Chyba při ukládání příspěvku', 'danger');
      }
    } catch (e) {
      console.error(e);
      this.showToast('Chyba komunikace se serverem', 'danger');
    }
  }

  async deleteCurrentPost() {
    const id = this.postIdInput.value;
    if (!id) return;
    if (!confirm('Opravdu chcete tento příspěvek smazat z disku?')) return;

    try {
      const res = await fetch(`/api/posts/${id}`, { method: 'DELETE' });
      if (res.ok) {
        await this.fetchPosts();
        this.renderDashboard();
        this.closePostModal();
        this.showToast('Příspěvek byl smazán', 'success');
      } else {
        this.showToast('Chyba při mazání příspěvku', 'danger');
      }
    } catch (e) {
      console.error(e);
      this.showToast('Chyba komunikace se serverem', 'danger');
    }
  }

  // ================= AI CONTEXT STUDIO =================

  async handleGeneratePrompt() {
    const type = this.aiPromptType.value;
    const formulaId = this.aiFormulaSelect.value;
    const topic = this.aiTopicInput.value;
    const photo = this.aiPhotoInput.value;

    try {
      const res = await fetch('/api/ai/prompt', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type, formula_id: formulaId, topic, photo_desc: photo })
      });
      const data = await res.json();
      this.promptOutputBox.innerText = data.prompt || 'Prázdný výstup';
      this.showToast('Vyladěný prompt byl vygenerován!', 'success');
    } catch (e) {
      console.error(e);
      this.showToast('Chyba při generování promptu', 'danger');
    }
  }

  async quickCopyMasterPrompt() {
    try {
      const res = await fetch('/api/ai/prompt', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: 'master_system' })
      });
      const data = await res.json();
      this.copyToClipboard(data.prompt, 'Kompletní Brand DNA zkopírována pro AI!');
    } catch (e) {
      this.showToast('Chyba při načítání brand promptu', 'danger');
    }
  }

  // ================= CALENDAR & FUNNEL OVERVIEW =================

  renderCalendar() {
    const container = document.getElementById('calendar-posts-list');
    if (!container) return;
    container.innerHTML = '';

    if (this.posts.length === 0) {
      container.innerHTML = '<p style="color:var(--text-muted);">Žádné naplánované příspěvky.</p>';
      return;
    }

    this.posts.forEach(p => {
      const item = document.createElement('div');
      item.style.padding = '14px 18px';
      item.style.backgroundColor = 'var(--surface-muted)';
      item.style.border = '1px solid var(--border)';
      item.style.borderRadius = 'var(--radius-md)';
      item.style.display = 'flex';
      item.style.alignItems = 'center';
      item.style.justifyContent = 'space-between';
      item.style.cursor = 'pointer';

      item.innerHTML = `
        <div style="display:flex; align-items:center; gap:16px;">
          <span style="font-weight:700; color:var(--primary); font-size:0.875rem;">${p.target_date || 'Bez data'}</span>
          <div>
            <strong style="font-size:0.9375rem; color:var(--text-primary);">${this.escapeHtml(p.title || '')}</strong>
            <p style="font-size:0.8125rem; color:var(--text-secondary);">${this.escapeHtml(p.hook || '')}</p>
          </div>
        </div>
        <div style="display:flex; align-items:center; gap:10px;">
          ${this.renderCategoryBadge(p.category)}
          ${this.renderStatusBadge(p.status)}
        </div>
      `;
      item.addEventListener('click', () => this.openPostModal(p.id));
      container.appendChild(item);
    });
  }

  // ================= UTILITIES =================

  copyToClipboard(text, successMsg = 'Zkopírováno!') {
    navigator.clipboard.writeText(text).then(() => {
      this.showToast(successMsg, 'success');
    }).catch(() => {
      this.showToast('Nepodařilo se zkopírovat text', 'warning');
    });
  }

  showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = 'toast';
    
    let color = 'var(--primary)';
    if (type === 'success') color = 'var(--success)';
    if (type === 'danger') color = 'var(--danger)';
    if (type === 'warning') color = 'var(--warning)';

    toast.innerHTML = `<span style="display:inline-block; width:8px; height:8px; border-radius:50%; background-color:${color};"></span><span>${this.escapeHtml(message)}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateY(12px)';
      toast.style.transition = 'all 0.25s ease';
      setTimeout(() => toast.remove(), 250);
    }, 3200);
  }

  escapeHtml(str) {
    if (!str) return '';
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  escapeJs(str) {
    if (!str) return '';
    return str.replace(/'/g, "\\'").replace(/"/g, '\\"');
  }
}

// Instantiate on load
document.addEventListener('DOMContentLoaded', () => {
  window.app = new SocialPlannerApp();
});
