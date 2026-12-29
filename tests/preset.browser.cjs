// Run after node build.mjs with Playwright installed. CHROME_PATH is optional.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const { chromium } = require('playwright');

const url = pathToFileURL(path.resolve(__dirname, '../dist/index.html')).href;
const templates = {
  temp: ['温度监测', 'FB_Temperature', 'feedback', '95', '#feedback > REAL#95.0'],
  level: ['液位监测', 'FB_Level', 'levelPct', '20', '#levelPct < INT#20'],
  signal: ['状态检测', 'FB_Status', 'faulted', 'true', '#faulted = TRUE']
};

test('template selection and unsaved changes', async t => {
  const browser = await chromium.launch({executablePath:process.env.CHROME_PATH});
  t.after(() => browser.close());
  for (const width of [1440,390]) {
    await t.test('width '+width, async () => {
      const page = await browser.newPage({viewport:{width,height:850}});
      page.setDefaultTimeout(4000);
      const prompts = [], errors = [];
      let accept = false;
      page.on('pageerror', e => errors.push(e.message));
      page.on('dialog', async dialog => {
        prompts.push(dialog.message());
        if (accept) await dialog.accept();
        else await dialog.dismiss();
      });
      await page.goto(url);
      const picker = page.locator('#preset');
      const check = async id => {
        const [label,block,source,limit,expression] = templates[id];
        assert.equal(await picker.inputValue(),id);
        assert.equal(await picker.locator('option:checked').textContent(),label);
        assert.equal(await page.inputValue('#project'),label);
        assert.equal(await page.inputValue('#block'),block);
        assert.equal(await page.inputValue('[name=source]'),source);
        assert.equal(await page.inputValue('[name=threshold]'),limit);
        assert.ok((await page.innerText('#result')).includes(expression));
        assert.equal(await page.innerText('#filename'),block+'.scl');
      };
      await check('temp');
      await picker.click();
      await page.keyboard.press('Escape');
      await picker.press('ArrowDown');
      await check('level');
      for (const id of ['signal','temp','temp','level']) {
        await picker.selectOption(id);
        await check(id);
      }
      assert.deepEqual(prompts,[]);

      await page.fill('#block','FB_User');
      await picker.selectOption('temp');
      assert.equal(prompts.length,1);
      assert.equal(await picker.inputValue(),'level');
      assert.equal(await page.inputValue('#block'),'FB_User');
      assert.ok((await page.innerText('#result')).includes('FB_User'));
      await page.fill('#block','FB_Level');
      await picker.selectOption('signal');
      await check('signal');
      assert.equal(prompts.length,1,'undoing an edit must clear the warning');

      await page.fill('#block','');
      await picker.selectOption('temp');
      assert.equal(prompts.length,2);
      assert.equal(await picker.inputValue(),'signal');
      assert.equal(await page.inputValue('#block'),'');
      accept = true;
      await picker.selectOption('temp');
      accept = false;
      assert.equal(prompts.length,3);
      await check('temp');
      await picker.selectOption('level');
      await page.click('#save');
      await page.reload();
      await check('level');
      await page.fill('[name=threshold]','12');
      await page.click('#save');
      await page.reload();
      assert.equal(await picker.locator('option:checked').textContent(),'自定义配置');
      assert.equal(await page.inputValue('[name=threshold]'),'12');
      await picker.selectOption('signal');
      await check('signal');
      assert.equal(prompts.length,3);
      assert.deepEqual(errors,[]);
      await page.close();
    });
  }
});
