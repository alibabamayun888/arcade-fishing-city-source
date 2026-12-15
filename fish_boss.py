# -*- coding=utf-8 -*-
'''
Created on 2016年7月5日

@author: liaoxx
'''

import random, time, json
import freetime.util.log as ftlog
from freetime.entity.msg import MsgPack
from fish.entity.config import FISH_GAMEID
from fish.entity.msg import GameMsg
from fish.entity import config
from fish.entity import util
from fish.entity.timer import FishTableTimer
from hall.entity import hallconf
import poker.util.timestamp as pktimestamp
from fish.servers.util.rpc import user_rpc
from freetime.core.timer import FTTimer
from poker.entity.configure import gdata

class FishBoss(object):
    def __init__(self, table):
        self.table = table
        self.bossTimer = FishTableTimer(self.table)
        self._setBossTimer()
        

    def _setBossTimer(self):
        interval = random.randint(180, 420)
        ftlog.debug("fishBoss timer:", interval)
        self.bossTimer.setup(interval, "fish_boss_start", {})   

    def fishBossStart(self, *argl):
        msg = MsgPack()
        msg.setCmd('boss')
        msg.setResult('gameId', FISH_GAMEID) 
        msg.setResult('action', "start") 
        GameMsg.send_msg(msg, self.table.getBroadcastUids())          
        self.table.insertFishGroup("fishBoss")
        ftlog.debug("insert a fishBoss")
        self._setBossTimer()
        return 0
    
    def fishBossStartTest(self, *argl):
        msg = MsgPack()
        msg.setCmd('boss')
        msg.setResult('gameId', FISH_GAMEID) 
        msg.setResult('action', "start") 
        GameMsg.send_msg(msg, self.table.getBroadcastUids())          
        self.table.insertFishGroup("fishBoss")
        ftlog.debug("insert a fishBoss")
        return 0
    
    
    
    def bossDeal(self, fishType, player):
        pass

    def onFreezeTable(self, delayed):
        leftTime = self.bossTimer.getTimeLeft()
        self.bossTimer.reset(leftTime + delayed)        





class PhoneFareBoss(object):

    def __init__(self, table=None):
        self.table = table
        self.freshTsDelta = 3600
        self.nextRefreshTs = self._getNextFreshTime()

        if table:
            self._start()

    def _start(self):
        self.bossTimer = FishTableTimer(self.table)
        self._setPhonefareBossTimer()

    def _getNextFreshTime(self):
        nowTs = int(time.time())
        dayFirst = pktimestamp.getDayStartTimestamp(nowTs) + 25 * 60
        tsDelta = self.freshTsDelta

        segNum = 24 * 60 * 60 / self.freshTsDelta
        for i in range(0, segNum + 1):
            nextFreshTs = dayFirst + i * tsDelta
            if nowTs < nextFreshTs:
                return nextFreshTs

    def _setPhonefareBossTimer(self):
        """ 在gt server 上按时插入话费鱼   TODO : 刷新应该使用事件的方式统一触发


        :return:
        """
        nowTs = int(time.time())
        interval = self.nextRefreshTs - nowTs
        self.nextRefreshTs += self.freshTsDelta

        ftlog.debug("PhoneFareBoss timer:", interval)
        self.bossTimer.setup(interval, "phone_fare_boss_start", {})

    def _isInForbiddenTime(self):
        nowTs = int(time.time())
        dayStart = pktimestamp.getDayStartTimestamp(nowTs)
        return nowTs >= dayStart and nowTs <= dayStart + 60 * 60 * 10

    def fishPhonefareBossStart(self, *argl):
        #msg = MsgPack()
        #msg.setCmd('boss')
        #msg.setResult('gameId', FISH_GAMEID)
        #msg.setResult('action', "start")
        #GameMsg.send_msg(msg, self.table.getBroadcastUids())


        isOpen = config.getPublic("isPhonefareBossOpen", 0)
        ftlog.debug("isPhonefareBossOpen is ", isOpen)

        if  self._isInForbiddenTime() or \
            not isOpen or \
            not self.table.doseSendSpBossMsg():
            pass
        else:
            self.table.insertFishGroup("phoneFareBoss")
        #ftlog.debug("insert a fishBoss")
        self._setPhonefareBossTimer()
        return 0

    def fishPhonefareBossStartTest(self, *argl):
        #msg = MsgPack()
        #msg.setCmd('boss')
        #sg.setResult('gameId', FISH_GAMEID)
        #msg.setResult('action', "start")
        #GameMsg.send_msg(msg, self.table.getBroadcastUids())
        self.table.insertFishGroup("phoneFareBoss")
        ftlog.debug("insert a phoneFareBoss")
        return 0


    def bossDeal(self, fishType, player):
        pass

    def onFreezeTable(self, delayed):
        leftTime = self.bossTimer.getTimeLeft()
        self.bossTimer.reset(leftTime + delayed)

    def sendPhonefareBossLed(self):
        isOpen = config.getPublic("isPhonefareBossOpen", 0)
        forbidClientIds = hallconf.getPublicConf("forbid_show_memcard_clientId",[])
        if not forbidClientIds and not self._isInForbiddenTime() and isOpen:
            msg = {
                   "action": "phonefareBossStart",
                   }
            user_rpc.sendLed(FISH_GAMEID, json.dumps(msg), 0, "hall28")

    def phoneFareBossLedTimer(self):
        """ 在ct server上统一发送led

        :return:
        """
        nowTs = int(time.time())
        interval = self.nextRefreshTs - nowTs
        self.nextRefreshTs += self.freshTsDelta

        ledInterval = interval - 180 if interval > 180 else 1
        FTTimer(ledInterval, self.sendPhonefareBossLed)
        FTTimer(interval, self.phoneFareBossLedTimer)


def _initialize(isCenter):
    #serverType = gdata.serverType()
    #if serverType == gdata.SRV_TYPE_CENTER:
    ftlog.debug(" start PhoneFareBoss led timer")
    phonefareBoss = PhoneFareBoss()
    phonefareBoss.phoneFareBossLedTimer()




