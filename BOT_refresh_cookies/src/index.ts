import { CronJob } from "cron";
import { server } from "./server.ts";




const job = new CronJob('0 26 16 * *  *', () => {
    console.log("ejecutando")
    server.execute()
})

job.start()