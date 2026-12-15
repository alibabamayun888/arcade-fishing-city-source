# -*- coding=utf-8 -*-
'''
Created on 2016年2月29日

@author: liaoxx
'''
from fish.entity.config import FISH_GAMEID
from poker.util import strutil
from fish.entity import config
from poker.entity.dao import sessiondata, userchip, onlinedata, gamedata
import time
from freetime.util import log as ftlog
from hall.entity import hallitemutil
from hall.entity import hallitem 

#table 上面不要用
def getClientId(uid):
    if uid < 10000:
        clientId = config.CLIENTID_ROBOT
    else:
        clientId = sessiondata.getClientId(uid)
    return  clientId

#table 上面不要用
def getClientIdVer(uid):
    if uid < 10000:
        clientId = config.CLIENT_VERSION_ROBOT
    else:
        clientId = sessiondata.getClientIdVer(uid)
    return  clientId


def isOnFishTable(userId):
    isOn = False
    locList = onlinedata.getOnlineLocList(userId)
    for loc in locList:
        roomId = loc[0]
        tableId = loc[1]
        seatId = loc[2]
        gId = roomId/10000000
        if gId == 28 and tableId > 0 and seatId > 0: 
            isOn =  True
            break
    return isOn   

#[{"name":"user:chip", "count":5}, {}] -> {"chip":5, ......}
itemListTransfer = hallitemutil.itemListTransfer


def getRewardStr(reward):
    strs = []
    for item in reward:
        itemId = item["name"]
        count = item["count"]
        itemKind = hallitem.itemSystem.findAssetKind(itemId)
        strs.append("%d%s%s" %(count, itemKind.units, itemKind.displayName))
    return "，".join(strs)
        

def hasChip(items):
    itemNames = [x["name"] for x in items]
    if "user:chip" in itemNames:
        return True
    return False

def getChip(items):
    hasChip = False
    chipFinal = 0
    for item in items:
        if item["name"] =="user:chip":
            chipFinal = item["count"]
            hasChip = True
            break
    return hasChip, chipFinal

def getBigRoomId(roomId):
    bigRoomId = roomId/10000
    return bigRoomId


def getWeek1DateStr(nowts):
    nt = time.localtime(nowts)  
    week = nt[6] + 1
    week1 = time.strftime('%Y-%m-%d',time.localtime(nowts - (int(week) -1)*3600 * 24))    
    return week1


def getWeek7DateStr(nowts):
    nt = time.localtime(nowts)  
    week = nt[6] + 1
    week7 = time.strftime('%Y-%m-%d',time.localtime(nowts + (7 - int(week))*3600 * 24))    
    return week7


def getTimeStampFromStr(strTime, formatTime = "%Y-%m-%d %H:%M:%S"):
    timeArray = time.strptime(strTime, formatTime)
    timeStamp = int(time.mktime(timeArray))
    return timeStamp


def timeStampToStr(ts, formatTime = "%Y-%m-%d %H:%M:%S"):
    t = time.localtime(ts)
    return time.strftime(formatTime, t) 



def todayStartTimeStamp():
    todayStr = time.strftime('%Y-%m-%d')
    t = time.strptime(todayStr, '%Y-%m-%d')
    return int(time.mktime(t))    
    
    
    
    
#count > 0, changType: 0 add 1 consume itemSystem
def addItems(gain, userId, eventId, intEventParam, roomId = 0):    
    userAssets = hallitem.itemSystem.loadUserAssets(userId)
    ud = []
    gd = []
    items = []
    for item in gain:            
        count = item["count"]
        assetKindId = item["name"]
        if assetKindId == "score" or assetKindId == "bullet" or assetKindId == "leftBullet":
            continue
        if assetKindId == "user:chip":
            delta, finalChip = userchip.incrChip(userId, FISH_GAMEID, count, 1,
                    eventId, intEventParam, getClientId(userId))
            ud.append({"name":"user:chip", "count":finalChip})   
            if delta != count:
                ftlog.error("addItemsErrorLog add user chip error,", userId, count, delta)
        elif assetKindId == "user:diamond":
            delta, finalDiamond = userchip.incrDiamond(userId, FISH_GAMEID, count, 1,
                    eventId, intEventParam, getClientId(userId))  
            ud.append({"name":"user:diamond", "count":finalDiamond})
            if delta != count:
                ftlog.error("addItemsErrorLog add user diamond error,", userId, count, delta)
        elif assetKindId == "user:coupon":
            delta, finalCoupon = userchip.incrCoupon(userId, FISH_GAMEID, count, 1,
                    eventId, intEventParam, getClientId(userId))  
            ud.append({"name":"user:coupon", "count":finalCoupon})
            if delta != count:
                ftlog.error("addItemsErrorLog add user coupon error,", userId, count, delta)
            
        elif assetKindId == "card":
            pass
            
        else:
            if count == 0:
                continue
            if count > 0:
                assetTuple = userAssets.addAsset(FISH_GAMEID, assetKindId, count,
                                                 int(time.time()),
                                                 eventId, intEventParam)
            else:
                assetTuple = userAssets.consumeAsset(FISH_GAMEID, assetKindId, -count,
                                                 int(time.time()),
                                                 eventId, intEventParam)                
            items.append({"name":assetKindId, "count":assetTuple[2]})
            delta = assetTuple[1]
            optCount = count if count > 0 else -count
            if delta != optCount:
                ftlog.error("addItemsErrorLog add user item error,", assetKindId, userId, count, delta)
            
    changed = {}
    if ud:
        changed["ud"] = ud
    if gd:
        changed['gd'] = gd
    if items:
        changed["items"] = items
    return changed




