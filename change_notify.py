# -*- coding=utf-8 -*-
'''
Created on 2016年3月19日

@author: liaoxx
'''

from poker.entity.dao import userchip
from poker.protocol.rpccore import markRpcCall
from poker.entity.biz import bireport
from poker.entity.dao import userchip
from fish.entity.config import FISH_GAMEID
from freetime.util import log as ftlog
from hall.entity import hallranking
from fish.entity import util
from fish.entity.msg import GameMsg
from poker.entity.dao import daoconst, daobase, userdata, gamedata
from hall.entity import hallitem
import time, copy
from freetime.entity.msg import MsgPack
from poker.entity.events.tyevent import ChargeNotifyEvent
from poker.protocol import router 
from fish.entity.event import ChipChangeEvent
from hall.entity import hallranking 

def changeNotify(uid, gid, attrs, broadcastUserIds = None):
    #attrs={"ud":[{},{}], "gd":[], "items":[]}
    msg = MsgPack()
    msg.setCmd('chg')
    msg.setResult('gameId', FISH_GAMEID) 
    msg.setResult('userId', uid)       
    if "ud" in attrs:
        ud = {}
        for item in attrs["ud"]:
            if item["name"] == "user:chip" :
                item["name"] = "chip"
                from fish.game import TGFish
                TGFish.getEventBus().publishEvent(ChipChangeEvent(uid, FISH_GAMEID, 0, item["count"]))
                
            elif item["name"] == "user:diamond":
                item["name"] = "diamond"
            elif item["name"] == "user:coupon":
                item["name"] = "coupon"
            ud[item["name"]] = item["count"]
        msg.setResult("ud", ud)
    if "gd" in attrs:
        gd = {}
        for item in attrs["gd"]:
            gd[item["name"]] = item["count"]
        msg.setResult("gd", gd)
    if "items" in attrs:
        itm = {}
        for item in attrs["items"]:
            itm[item["name"]] = item["count"]
        msg.setResult("itm", itm) 
    if broadcastUserIds: 
        GameMsg.send_msg(msg, broadcastUserIds)
    else:
        GameMsg.send_msg(msg, uid)
        
def changeNotify2(uid, gid, items, broadcastUserIds = None):
    #items=[{"name": "jack", "count": 2}, {}]
    ud = []
    items = []
    for item in items:
        if item["name"] in  ["user:chip", "user:diamond", "user:coupon"]:
            ud.append(item) 
        else:
            items.append(object)
    changeNotify(uid, gid, {"ud": ud, "items": items}, broadcastUserIds)  
    
def chargeNotify(chargeNotifyEvent):
    userId = chargeNotifyEvent.userId
    rmbs = chargeNotifyEvent.rmbs
    from fish.entity import dynamic_adjust
    dynamic_adjust.addDynamicAdjustBet(userId, rmbs)
    from poker.entity.dao import onlinedata    
    locList = onlinedata.getOnlineLocList(userId)

    print ("zxq charge 2 userId=", userId)
    for loc in locList:
        roomId = loc[0]
        tableId = loc[1]
        seatId = loc[2]
        gameId = roomId/10000000
        if gameId == 28 and tableId > 0 and seatId > 0:
            message = MsgPack()
            message.setCmd('table_call')
            message.setParam('action', "charge_notify")
            message.setParam('gameId', FISH_GAMEID)
            message.setParam('userId', userId)
            message.setParam('clientId', chargeNotifyEvent.clientId)
            message.setParam('roomId', roomId)
            message.setParam('tableId', tableId)
            message.setParam('seatId', seatId)
            router.sendTableServer(message, roomId) 
            print ("zxq charge 3 userId=", userId)
    from fish.entity import activity
    activity.addNewCharge(userId, rmbs)
            
            
def dealOffline(onLineChangedEvent):   
    clientId = onLineChangedEvent.clientId
    userId = onLineChangedEvent.userId
    locs = onLineChangedEvent.locs
    onFishTable = False
    for loc in locs:
        _, tableId , _ = loc[0], loc[1], loc[2]
        if str(tableId).startswith("28"):
            onFishTable = True
    if not onFishTable:
        ftlog.debug("user offline not on table set rank", userId)
        timestamp = int(time.time())  
        finalChip, finalCharm = userdata.getAttrs(userId, ['chip', 'charm'])  
        finalExp = gamedata.getGameAttrInt(userId, 28, "exp")  
        ftlog.debug("zhangxq setUserByInputType 00000", userId,finalChip, finalExp, finalCharm)     
        hallranking.rankingSystem.setUserByInputType(FISH_GAMEID, hallranking.TYRankingInputTypes.CHIP,
                                         userId, finalChip, timestamp) 
        hallranking.rankingSystem.setUserByInputType(FISH_GAMEID, hallranking.TYRankingInputTypes.FISH_EXP,
                                         userId, finalExp, timestamp)                                                  
        hallranking.rankingSystem.setUserByInputType(FISH_GAMEID, hallranking.TYRankingInputTypes.CHARM,
                                         userId, finalCharm, timestamp)  
        
        
    
def mergeChange(changed1, changed2):
    changed = copy.deepcopy(changed1)
    for key in ["ud", "gd", "items"]:
        if key in changed2:
            if key not in changed:
                changed[key] = copy.deepcopy(changed2[key])
            else:            
                for item in changed2[key]:
                    for it in changed[key]:
                        if it["name"] == item["name"]:
                            it["count"] = item["count"]
                            break
                    else:
                        changed[key].append(item)
                    
    return changed
            
    
    
    
    
    
    
    
    

