class YtdlOptions:
    def __init__(self,format,outtmpl,noplaylist,quiet,js_runtimes,cookiefile,postprocessors=None):
        self.format=format
        self.outtmpl= outtmpl
        self.noplaylist= noplaylist
        self.quiet= quiet
        self.js_runtimes=js_runtimes
        self.cookiefile=cookiefile
        self.postprocessors = postprocessors or []


    

    def setConfig(self):
        return{
            "format":self.format,
             "outtmpl": self.outtmpl,
            "noplaylist": self.noplaylist,
            "quiet": self.quiet,
            "js_runtimes": self.js_runtimes,
            "cookiefile": self.cookiefile,
            "postprocessors":self.postprocessors
        }