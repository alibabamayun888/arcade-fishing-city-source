
import freetime.util.log as ftlog
from poker.protocol.runhttp import getRequest
from poker.util import strutil

class WeChat(object):

    APP_KEY = "weixin0913xxorder"

    @classmethod
    def _createLinkString(cls, rparam):
        sk = rparam.keys()
        sk.sort()
        ret = ""
        for k in sk:
            ret = ret + str(k) + '=' + str(rparam[k]) + '&'
        return ret[:-1]

    @classmethod
    def checkHttpParamCode(cls, codeKey='code'):
        request = getRequest()
        args = request.args
        ftlog.debug('checkHttpParamCode->', args)
        rparam = {}
        for k, v in args.items() :
            rparam[k] = v[0]
        code = rparam[codeKey]
        del rparam[codeKey]
        signStr = cls._createLinkString(rparam)
        md5code = strutil.md5digest(str(cls.APP_KEY) + signStr + str(cls.APP_KEY))
        if md5code != code :
            return False
        return True

