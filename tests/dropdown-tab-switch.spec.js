/**
 * E2E tests: Category dropdown reliability across multiple tab switches
 *
 * Covers all 4 CustomDropdown instances:
 *   - #categoria-dropdown              (new client form, always visible on clientes tab)
 *   - #registro-categoria-dropdown     (add access record modal, via .add-registro-btn)
 *   - #edit-client-categoria-dropdown  (edit client modal, via .edit-client-btn)
 *   - #edit-registro-categoria-dropdown (edit access record modal, via .edit-registro-btn)
 *
 * Tests repeat tab switching 3+ times and verify each dropdown still
 * opens and selects correctly after the repeated switches, in both light and dark mode.
 *
 * The app stores data in localStorage (offline mode). Test data is seeded into
 * localStorage via page.addInitScript(), which runs before any app scripts load.
 */

const { test, expect } = require('@playwright/test');

const APP_URL = '/index.html';

const TABS = {
    clientes: '#clientes-tab',
    registros: '#registros-diarios-tab',
};

const TAB_CONTENTS = {
    clientes: '#clientes-tab-content',
    registros: '#registros-diarios-tab-content',
};

const YESTERDAY = new Date(Date.now() - 86400000).toISOString().slice(0, 10);

const TEST_CLIENT = {
    id: 'test-playwright-client-001',
    nome: 'Playwright Test Client',
    cpf: '000.000.000-01',
    telefone: '(00) 00000-0001',
    categoria: 'Cliente',
    bicicletas: [
        {
            id: 'test-playwright-bike-001',
            modelo: 'Bike Teste',
            marca: 'TestBrand',
            cor: 'Azul',
            numero: '0001',
            foto: '',
        },
    ],
    comentarios: [],
};

const TEST_REGISTRO = {
    id: 'test-playwright-registro-001',
    clienteId: 'test-playwright-client-001',
    bicicletaId: 'test-playwright-bike-001',
    data: YESTERDAY,
    entrada: '08:00',
    saida: '09:00',
    categoria: 'Cliente',
    dataHoraEntrada: `${YESTERDAY}T08:00:00`,
    dataHoraSaida: `${YESTERDAY}T09:00:00`,
    observacoes: '',
};

function seedLocalStorage({ client, registro }) {
    const clients = JSON.parse(localStorage.getItem('bicicletario_clients') || '[]');
    if (!clients.find((c) => c.id === client.id)) {
        clients.unshift(client);
        localStorage.setItem('bicicletario_clients', JSON.stringify(clients));
    }
    const registros = JSON.parse(localStorage.getItem('bicicletario_registros') || '[]');
    if (!registros.find((r) => r.id === registro.id)) {
        registros.unshift(registro);
        localStorage.setItem('bicicletario_registros', JSON.stringify(registros));
    }
}

async function loginAndGoToApp(page) {
    await page.goto(APP_URL);
    await page.waitForLoadState('domcontentloaded');

    const loginContainer = page.locator('#login-container');
    await expect(loginContainer).toBeVisible({ timeout: 10000 });

    await page.fill('#login-username', 'admin');
    await page.fill('#login-password', 'admin123');
    await page.click('#login-form button[type="submit"]');

    const passwordModal = page.locator('#password-change-modal');
    const modalVisible = await passwordModal.isVisible({ timeout: 3000 }).catch(() => false);
    if (modalVisible) {
        await page.fill('#new-password', 'admin123');
        await page.fill('#confirm-password', 'admin123');
        await page.click('#password-change-form button[type="submit"]');
        await page.waitForTimeout(500);
    }

    await expect(page.locator(TABS.clientes)).toBeVisible({ timeout: 10000 });
}

async function waitForTabContent(page, tab) {
    await expect(page.locator(TAB_CONTENTS[tab])).not.toHaveClass(/hidden/, { timeout: 5000 });
}

async function switchTabsMultipleTimes(page, times = 3) {
    for (let i = 0; i < times; i++) {
        await page.click(TABS.registros);
        await waitForTabContent(page, 'registros');
        await page.click(TABS.clientes);
        await waitForTabContent(page, 'clientes');
    }
}

async function switchToRegistrosAndBack(page, times = 3) {
    for (let i = 0; i < times; i++) {
        await page.click(TABS.clientes);
        await waitForTabContent(page, 'clientes');
        await page.click(TABS.registros);
        await waitForTabContent(page, 'registros');
    }
}

async function openDropdownAndSelectOption(page, dropdownId, optionValue) {
    const dropdownButton = page.locator(`#${dropdownId} .dropdown-button`);
    const dropdownMenu = page.locator(`#${dropdownId} .dropdown-menu`);
    const dropdownText = page.locator(`#${dropdownId} .dropdown-text`);

    await expect(dropdownMenu).toHaveClass(/hidden/, { timeout: 5000 });
    await dropdownButton.click();
    await expect(dropdownMenu).not.toHaveClass(/hidden/, { timeout: 5000 });

    await page.locator(`#${dropdownId} .dropdown-option[data-value="${optionValue}"]`).click();
    await expect(dropdownMenu).toHaveClass(/hidden/, { timeout: 5000 });
    await expect(dropdownText).toContainText(optionValue, { timeout: 5000 });
}

async function setTheme(page, theme) {
    await page.evaluate((t) => {
        localStorage.setItem('themePreference', t);
        if (t === 'dark') {
            document.documentElement.classList.add('dark');
        } else {
            document.documentElement.classList.remove('dark');
        }
    }, theme);
}

// ─── #categoria-dropdown (new client form) ────────────────────────────────────

test.describe('#categoria-dropdown — new client form', () => {
    test.beforeEach(async ({ page }) => {
        await loginAndGoToApp(page);
        await page.click(TABS.clientes);
        await waitForTabContent(page, 'clientes');
    });

    test('light mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'light');
        await switchTabsMultipleTimes(page, 3);
        await openDropdownAndSelectOption(page, 'categoria-dropdown', 'Cliente');
    });

    test('dark mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'dark');
        await switchTabsMultipleTimes(page, 3);
        await openDropdownAndSelectOption(page, 'categoria-dropdown', 'Lojista');
    });

    test('light mode: 5 consecutive tab switches — dropdown still functional', async ({ page }) => {
        await setTheme(page, 'light');
        await switchTabsMultipleTimes(page, 5);
        await openDropdownAndSelectOption(page, 'categoria-dropdown', 'Academia');
    });

    test('dark mode: 5 consecutive tab switches — dropdown still functional', async ({ page }) => {
        await setTheme(page, 'dark');
        await switchTabsMultipleTimes(page, 5);
        await openDropdownAndSelectOption(page, 'categoria-dropdown', 'Ifood');
    });

    test('light mode: all options remain selectable after tab switches', async ({ page }) => {
        await setTheme(page, 'light');
        const options = ['Cliente', 'Lojista', 'Ifood', 'Academia'];

        for (const optionValue of options) {
            await switchTabsMultipleTimes(page, 3);
            await openDropdownAndSelectOption(page, 'categoria-dropdown', optionValue);
        }
    });
});

// ─── #registro-categoria-dropdown (add access record modal) ───────────────────

test.describe('#registro-categoria-dropdown — add access record modal', () => {
    test.beforeEach(async ({ page }) => {
        await page.addInitScript(seedLocalStorage, { client: TEST_CLIENT, registro: TEST_REGISTRO });
        await loginAndGoToApp(page);
    });

    test('light mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'light');

        await page.click(TABS.clientes);
        await waitForTabContent(page, 'clientes');
        await switchTabsMultipleTimes(page, 3);

        const clientItem = page.locator(`.client-item[data-id="${TEST_CLIENT.id}"]`);
        await expect(clientItem).toBeVisible({ timeout: 8000 });
        await clientItem.click();

        const addRegistroBtn = page.locator(`.add-registro-btn[data-bike-id="${TEST_CLIENT.bicicletas[0].id}"]`);
        await expect(addRegistroBtn).toBeVisible({ timeout: 5000 });
        await addRegistroBtn.click();
        await expect(page.locator('#add-registro-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'registro-categoria-dropdown', 'Cliente');
        await page.locator('#cancel-add-registro').click();
    });

    test('dark mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'dark');

        await page.click(TABS.clientes);
        await waitForTabContent(page, 'clientes');
        await switchTabsMultipleTimes(page, 3);

        const clientItem = page.locator(`.client-item[data-id="${TEST_CLIENT.id}"]`);
        await expect(clientItem).toBeVisible({ timeout: 8000 });
        await clientItem.click();

        const addRegistroBtn = page.locator(`.add-registro-btn[data-bike-id="${TEST_CLIENT.bicicletas[0].id}"]`);
        await expect(addRegistroBtn).toBeVisible({ timeout: 5000 });
        await addRegistroBtn.click();
        await expect(page.locator('#add-registro-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'registro-categoria-dropdown', 'Lojista');
        await page.locator('#cancel-add-registro').click();
    });
});

// ─── #edit-client-categoria-dropdown (edit client modal) ─────────────────────

test.describe('#edit-client-categoria-dropdown — edit client modal', () => {
    test.beforeEach(async ({ page }) => {
        await page.addInitScript(seedLocalStorage, { client: TEST_CLIENT, registro: TEST_REGISTRO });
        await loginAndGoToApp(page);
        await page.click(TABS.clientes);
        await waitForTabContent(page, 'clientes');
    });

    test('light mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'light');
        await switchTabsMultipleTimes(page, 3);

        const editBtn = page.locator('.edit-client-btn').first();
        await expect(editBtn).toBeVisible({ timeout: 8000 });
        await editBtn.click();
        await expect(page.locator('#edit-client-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'edit-client-categoria-dropdown', 'Ifood');
        await page.locator('#cancel-edit-client').click();
    });

    test('dark mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'dark');
        await switchTabsMultipleTimes(page, 3);

        const editBtn = page.locator('.edit-client-btn').first();
        await expect(editBtn).toBeVisible({ timeout: 8000 });
        await editBtn.click();
        await expect(page.locator('#edit-client-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'edit-client-categoria-dropdown', 'Academia');
        await page.locator('#cancel-edit-client').click();
    });

    test('light mode: 5 tab switches — edit-client dropdown still works', async ({ page }) => {
        await setTheme(page, 'light');
        await switchTabsMultipleTimes(page, 5);

        const editBtn = page.locator('.edit-client-btn').first();
        await expect(editBtn).toBeVisible({ timeout: 8000 });
        await editBtn.click();
        await expect(page.locator('#edit-client-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'edit-client-categoria-dropdown', 'Lojista');
        await page.locator('#cancel-edit-client').click();
    });
});

// ─── #edit-registro-categoria-dropdown (edit access record modal) ─────────────

test.describe('#edit-registro-categoria-dropdown — edit access record modal', () => {
    test.beforeEach(async ({ page }) => {
        await page.addInitScript(seedLocalStorage, { client: TEST_CLIENT, registro: TEST_REGISTRO });
        await loginAndGoToApp(page);
        await page.click(TABS.registros);
        await waitForTabContent(page, 'registros');
        await page.fill('#daily-records-date', YESTERDAY);
        await page.dispatchEvent('#daily-records-date', 'change');
        await expect(page.locator('.edit-registro-btn').first()).toBeVisible({ timeout: 8000 });
    });

    test('light mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'light');
        await switchToRegistrosAndBack(page, 3);

        await page.click(TABS.registros);
        await waitForTabContent(page, 'registros');
        await page.fill('#daily-records-date', YESTERDAY);
        await page.dispatchEvent('#daily-records-date', 'change');

        const editBtn = page.locator('.edit-registro-btn').first();
        await expect(editBtn).toBeVisible({ timeout: 8000 });
        await editBtn.click();
        await expect(page.locator('#edit-registro-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'edit-registro-categoria-dropdown', 'Cliente');
        await page.locator('#cancel-edit-registro').click();
    });

    test('dark mode: opens and selects correctly after 3 tab switches', async ({ page }) => {
        await setTheme(page, 'dark');
        await switchToRegistrosAndBack(page, 3);

        await page.click(TABS.registros);
        await waitForTabContent(page, 'registros');
        await page.fill('#daily-records-date', YESTERDAY);
        await page.dispatchEvent('#daily-records-date', 'change');

        const editBtn = page.locator('.edit-registro-btn').first();
        await expect(editBtn).toBeVisible({ timeout: 8000 });
        await editBtn.click();
        await expect(page.locator('#edit-registro-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'edit-registro-categoria-dropdown', 'Lojista');
        await page.locator('#cancel-edit-registro').click();
    });

    test('light mode: 5 tab switches — edit-registro dropdown still works', async ({ page }) => {
        await setTheme(page, 'light');
        await switchToRegistrosAndBack(page, 5);

        await page.click(TABS.registros);
        await waitForTabContent(page, 'registros');
        await page.fill('#daily-records-date', YESTERDAY);
        await page.dispatchEvent('#daily-records-date', 'change');

        const editBtn = page.locator('.edit-registro-btn').first();
        await expect(editBtn).toBeVisible({ timeout: 8000 });
        await editBtn.click();
        await expect(page.locator('#edit-registro-modal')).toBeVisible({ timeout: 5000 });

        await openDropdownAndSelectOption(page, 'edit-registro-categoria-dropdown', 'Ifood');
        await page.locator('#cancel-edit-registro').click();
    });
});
