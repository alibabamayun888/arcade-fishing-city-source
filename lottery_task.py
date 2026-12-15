# -*- coding=utf-8 -*-
'''
Created on 2016年4月11日

@author: liaoxx
'''

import random, time
import freetime.util.log as ftlog
from fish.entity.event import CatchEvent, LeaveTableEvent
from freetime.core.timer import FTTimer
from freetime.entity.msg import MsgPack
from fish.entity.config import FISH_GAMEID
from fish.entity.msg import GameMsg
from fish.entity import config
from fish.entity import util
import poker.entity.events.tyeventbus as pkeventbus
from poker.entity.events.tyevent import EventConfigure
from poker.entity.dao import gamedata
from fish.entity import change_notify



def getLotteryTaskReward(player, broadcastUids):
    userId = player.userId
    ret = {"reason": 0, "reward":{}}
    lotteryPool = player.lotteryPool
    lotteryFishNum = player.lotteryFishNum
        
    ftlog.debug("lotteryPool, lotteryFishNum", lotteryPool, lotteryFishNum)
        
    lotteryRewardFishNumThreshold = config.getPublic("lotteryRewardFishNumThreshold", 0)     
    ftlog.debug("lotteryRewardFishNumThreshold", lotteryRewardFishNumThreshold)       
    if lotteryFishNum < lotteryRewardFishNumThreshold:
        ret["reason"] = 1
    else:
        gamedata.setGameAttr(userId, FISH_GAMEID, "lotteryPool", 0)
        player.lotteryPool = 0
        gamedata.setGameAttr(userId, FISH_GAMEID, "lotteryFishNum", 0)
        player.lotteryFishNum = 0
        thresholds = config.getLotteryTaskThreshholds()
        level = 0
        for i in range(len(thresholds)):
            if (i == len(thresholds) - 1 
                or lotteryPool >= thresholds[i] and lotteryPool < thresholds[i + 1]):
                level = i
                break
        prize = config.getLotteryTaskConf(level)
        minValue = prize["minValue"]
        maxValue = prize["maxValue"]
        lotteryPool = int(lotteryPool * 1.3)
        if lotteryPool < minValue:
            lotteryPool = minValue
        if lotteryPool > maxValue:
            lotteryPool = maxValue
        intervals = prize["valueIntervals"]
        ftlog.debug("value intervals:", intervals)
        matchedIntervals = []
        for v in intervals:
            if lotteryPool >= v[0]["value"] and lotteryPool <= v[1]["value"]:
                matchedIntervals.append(v)
        ftlog.debug("matchedIntervals:", matchedIntervals, len(matchedIntervals) -1)
        index = random.randint(0, len(matchedIntervals) -1)
        interval = matchedIntervals[index]
        ftlog.debug("selected interval:", interval)
        index2 = random.randint(interval[0]["value"], interval[1]["value"])
        ftlog.debug("random int", index2, lotteryPool)
        if index2 <= lotteryPool:
            selected = interval[1]
        else:
            selected = interval[0]  
        ftlog.debug("selected prize", selected)
        ret["reward"] = {"level": level, "prize": selected["prizeName"] }   
        ret["changed"] = player.economicData.addGain([selected], "LOTTERY_TASK_REWARD", player.table.roomId) 
        change_notify.changeNotify(userId, FISH_GAMEID, 
                                   ret["changed"], broadcastUids) 
        
        from fish.game import TGFish
        from fish.entity.event import LotteryEvent
        TGFish.getEventBus().publishEvent(LotteryEvent(userId, FISH_GAMEID, player))
        
               
        
    return ret
    

    
        