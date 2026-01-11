import { chromium } from '@playwright/test'
import envs from '../../config/envs.config.ts';
import type { IAutomation } from '../../application/ports/IAutomation.ts';


export class playwrightYoutubeCookies implements IAutomation {
    async execute() {
        const context = await chromium.launchPersistentContext(envs.SESSION, {
            channel: "msedge",
            headless: envs.NO_VISIBLEBROWSER=="false"?false:true,
            args: ['--disable-blink-features=AutomationControlled']});

        const page = await context.newPage();

        await page.goto("https://www.youtube.com");
        await page.waitForTimeout(10000);
        const cookies= await context.cookies()
        await page.close()
        await context.close()
     

        return cookies

    }
}