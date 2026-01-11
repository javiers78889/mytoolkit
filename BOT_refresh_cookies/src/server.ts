import { IAutomationImpl } from "./infrastructure/Automation/IAutomation.Impl.ts";
import { playwrightRender } from "./infrastructure/Automation/PlaywrightRender.Automation.ts";
import { playwrightYoutubeCookies } from "./infrastructure/Automation/PlaywrightYoutube.Automation.ts";
import { CookiesDatasource } from "./infrastructure/datasources/cookies.datasource.ts"
import { NetscapeCookies } from "./infrastructure/NetscapeCookies/NetscapeCookies.ts";




export class server {


    static async execute() {
        try {

            
            const youtube = new playwrightYoutubeCookies()
            const cookies = await youtube.execute()
            const netscape= new NetscapeCookies(cookies)
            netscape.execute()
            const cookiesSource = new CookiesDatasource().get();
            const render = new playwrightRender(cookiesSource)
            const automatizations = new IAutomationImpl([render])
            automatizations.execute()

            console.log("Cookies actualizadas correctamente")
        } catch (error) {
            console.error("error al ejecutar:", error)

        }



    }
}



