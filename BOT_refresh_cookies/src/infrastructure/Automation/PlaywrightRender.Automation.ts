import { chromium } from '@playwright/test'
import envs from '../../config/envs.config.ts'
import type { IAutomation } from '../../application/ports/IAutomation.ts'


export class playwrightRender implements IAutomation {


    private cookies: string

    constructor(cookies: string) {

        this.cookies = cookies

    }

    async execute() {
        const context = await chromium.launchPersistentContext(`${envs.SESSION}/default`, {
            channel: "msedge",
            headless: envs.NO_VISIBLEBROWSER=="false"?false:true,
            args: ['--disable-blink-features=AutomationControlled']
        });

        const page = await context.newPage();

        await page.goto(envs.RENDER);
        await page.waitForTimeout(2000)
        await page.click('#secret-files button:has-text("Edit")');
        await page.waitForTimeout(2000)
        await page.click('button svg[aria-label="View secret file"]')
        await page.waitForTimeout(2000)
        //await new Promise((() => { }))
        await page.fill('#\\:r1u\\:', this.cookies);
        await page.waitForTimeout(2000)
        await page.click('button:has-text("Done")')
        await page.waitForTimeout(2000)
        await page.click('button:has-text("Save and deploy")')
        await page.goto(envs.RENDER)
        await page.waitForTimeout(20000)
        const element = await page.$('td.type-body-02 span[title="Deployed"]');
        element?console.log("Cookies actualizadas correctamente"):console.log("Error al actualizar las cookies - timeout");
        //await page.close()
        //await context.close()
    }
}