// Local engineering evidence in a separate, disposable Chrome profile.
import fs from 'node:fs/promises';
import {createRequire} from 'node:module';
const cfg=JSON.parse(await fs.readFile(process.argv[2],'utf8'));
const require=createRequire(cfg.nodeModules+'/__runtime__.cjs');
const {chromium}=require('playwright');
const browser=await chromium.launch({channel:'chrome',headless:true});
const result={browser:await browser.version(),mode:'automated headless Google Chrome; no human/manual execution claimed',axe:[],keyboard:[],xss:[]};
try {
 const context=await browser.newContext({viewport:{width:1440,height:900}});
 const page=await context.newPage();let dialogs=0;page.on('dialog',async d=>{dialogs++;await d.dismiss();});
 const axe=await fs.readFile(cfg.axePath,'utf8');
 async function audit(path,label){await page.goto(cfg.url+path);await page.evaluate(src=>(0,eval)(src),axe);const a=await page.evaluate(()=>window.axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa']}}));result.axe.push({page:label,width:page.viewportSize().width,axeVersion:a.testEngine.version,criticalSerious:a.violations.filter(v=>['critical','serious'].includes(v.impact)),otherViolations:a.violations.filter(v=>!['critical','serious'].includes(v.impact)).map(v=>({id:v.id,impact:v.impact}))});}
 for(const width of [1440,390]){await page.setViewportSize({width,height:900});await audit('/register','register');await audit('/login','login');}
 await page.goto(cfg.url+'/login');await page.getByLabel('Username',{exact:true}).fill(cfg.owner);await page.getByLabel('Password',{exact:true}).fill(cfg.password);await page.getByRole('button',{name:'Sign in',exact:true}).click();
 for(const width of [1440,390]){await page.setViewportSize({width,height:900});await audit('/','dashboard');await audit(cfg.unitPath,'populated unit');await audit(cfg.unitPath+'/assign/rank','assign rank');if(cfg.groupPath)await audit(cfg.groupPath,'private group chat');}
 await fs.writeFile(cfg.output,JSON.stringify(result,null,2));
 await page.goto(cfg.url+cfg.unitPath);
 result.xss.push({view:'unit/profile/event/message fields',injectedElements:await page.locator('script, img[onerror], [onclick]').count(),dialogs,escapedPayloadVisible:(await page.locator('body').innerText()).includes(cfg.markup)});
 if(cfg.groupPath){await page.goto(cfg.url+cfg.groupPath);result.xss.push({view:'group name and group message',injectedElements:await page.locator('script, img[onerror], [onclick]').count(),dialogs,escapedPayloadVisible:(await page.locator('body').innerText()).includes(cfg.markup)});}
 const kctx=await browser.newContext({viewport:{width:1280,height:900}});const kb=await kctx.newPage();
 async function focus(selector){for(let i=0;i<100;i++){await kb.keyboard.press('Tab');if(await kb.locator(selector).first().evaluate(e=>e===document.activeElement)){const style=await kb.locator(selector).first().evaluate(e=>({outline:getComputedStyle(e).outlineStyle,width:getComputedStyle(e).outlineWidth}));if(style.outline==='none'||style.width==='0px')throw new Error('No visible keyboard focus: '+selector);return;}}throw new Error('Unreachable keyboard control: '+selector);}
 await kb.goto(cfg.url+'/register');
 for(const [sel,value] of [['input[name=name]','Fictional Keyboard User'],['input[name=username]','keyboard_fixture'],['input[name=password]',cfg.password]]){await focus(sel);await kb.keyboard.type(value);}
 await focus('main form button');await Promise.all([kb.waitForURL('**/login'),kb.keyboard.press('Enter')]);result.keyboard.push({task:'register',passed:true});
 await page.goto(cfg.url+cfg.unitPath);await page.locator('form[action="'+cfg.unitPath+'/members"] input[name=username]').fill('keyboard_fixture');await page.locator('form[action="'+cfg.unitPath+'/members"] button').click();
 await focus('input[name=username]');await kb.keyboard.type('keyboard_fixture');await focus('input[name=password]');await kb.keyboard.type(cfg.password);await focus('main form button');await Promise.all([kb.waitForURL(cfg.url+'/'),kb.keyboard.press('Enter')]);result.keyboard.push({task:'sign in',passed:true});
 await focus('a[href="'+cfg.unitPath+'"]');await Promise.all([kb.waitForURL('**'+cfg.unitPath),kb.keyboard.press('Enter')]);
 await focus('textarea[name=body]');await kb.keyboard.type('Fictional keyboard message');await focus('form[action="'+cfg.unitPath+'/messages"] button');await Promise.all([kb.waitForNavigation({waitUntil:'load'}),kb.keyboard.press('Enter')]);if(!(await kb.locator('body').innerText()).includes('Fictional keyboard message'))throw new Error('Message missing');result.keyboard.push({task:'post message',passed:true});
 await focus('select[name=status]');await kb.keyboard.press('a');await focus('form[action$="/respond"] button');await Promise.all([kb.waitForNavigation({waitUntil:'load'}),kb.keyboard.press('Enter')]);if(!(await kb.locator('body').innerText()).includes('attending'))throw new Error('Response missing');result.keyboard.push({task:'respond to event',passed:true});
 await focus('header form button');await Promise.all([kb.waitForURL('**/login'),kb.keyboard.press('Enter')]);result.keyboard.push({task:'sign out',passed:true});
 await kctx.close();await context.close();
 result.accessibilityPassed=result.axe.every(a=>a.criticalSerious.length===0);
 result.xssAutomatedPassed=result.xss.every(x=>x.injectedElements===0&&x.dialogs===0&&x.escapedPayloadVisible);
 await fs.writeFile(cfg.output,JSON.stringify(result,null,2));
 if(!result.accessibilityPassed||!result.xssAutomatedPassed)process.exitCode=1;
}finally{await browser.close();}
