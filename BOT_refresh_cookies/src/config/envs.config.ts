import dotenv from 'dotenv'


dotenv.config()




const envs={

    COOKIES_PATH:process.env.COOKIES_PATH!,
    RENDER:process.env.RENDER_SCREEN!,
    SESSION:process.env.SESSION_NAV!,
    NO_VISIBLEBROWSER:process.env.NON_BROWSER_VISIBLE,
    RENDER_DASHBOARD:process.env.RENDER_DASHBOARD
}



export default envs