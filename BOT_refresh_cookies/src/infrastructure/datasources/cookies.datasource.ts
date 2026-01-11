import type { IDatasource } from "../../application/ports/IDatasource.ts"
import envs from "../../config/envs.config.ts"
import fs from 'node:fs'


export class CookiesDatasource implements IDatasource{
    private cookiesPath=envs.COOKIES_PATH
    private cookies:string


    constructor(){
       this.cookies=fs.readFileSync(this.cookiesPath,'utf8');
    }


    get(){

        return this.cookies
        
    }
}