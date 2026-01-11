import type { IAutomation } from "../../application/ports/IAutomation.ts"

export class IAutomationImpl {
    private readonly automations: IAutomation[];
    constructor(automations:IAutomation[]) {
        this.automations=automations

     }




    async execute() {
        
        for(const e of this.automations){
            await e.execute()
        }

    }



}