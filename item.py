# -*- coding=utf-8 -*-
'''
Created on 2016年7月6日

@author: liaoxx
'''
from fish.entity.config import FISH_GAMEID
from fish.entity import change_notify
from hall.entity import hallitem, hallvip
from poker.entity.dao import userchip
import time
import freetime.util.log as ftlog


def doBuyItemDmd(userId, clientId, itemId, count):
    ret = {"code": 0}
    kindId = "item:%d" % itemId
    itemKind = hallitem.itemSystem.findItemKind(itemId)
    if not itemKind:
        ret["code"] = 3
    else:
        buyPriceDiamond = itemKind.buyPriceDiamond
        vipBuyLimit = itemKind.vipBuyLimit  
        if buyPriceDiamond == 0:
            ret["code"] =  4   
        else:
            buyDeadLine = itemKind.buyDeadLine
            ftlog.debug("buyDeadLine", buyDeadLine, itemId)
            if buyDeadLine != 0 and int(time.time()) >= buyDeadLine:
                ret["code"] = 5
            else:
                vipInfo  = hallvip.userVipSystem.getVipInfo(userId) 
                if vipInfo["level"] < vipBuyLimit:
                    ret["code"] =  2
                else:
                    delta, finalDiamond = userchip.incrDiamond(userId, FISH_GAMEID, -buyPriceDiamond*count, 0,
                            "FISH_BUY_ITEM_CONSUME", 0, clientId)  
                    
                    if delta != -buyPriceDiamond*count:
                        ret["code"] = 1
                    else:
                        ud = []
                        items = []
                        ud.append({"name":"user:diamond", "count":finalDiamond})
                        userAssets = hallitem.itemSystem.loadUserAssets(userId)
                        assetTuple = userAssets.addAsset(FISH_GAMEID, kindId, count,
                                                         int(time.time()),
                                                         "FISH_BUY_ITEM_GAIN", 0)
                        items.append({"name":kindId, "count":assetTuple[2]})
                        changed = {}
                        changed["ud"] = ud
                        changed["items"] = items   
                        change_notify.changeNotify(userId, FISH_GAMEID, changed) 
                        
                        from fish.game import TGFish
                        from fish.entity.event import UseDiamondEvent
                        TGFish.getEventBus().publishEvent(UseDiamondEvent(userId, FISH_GAMEID, buyPriceDiamond*count))
                    
    return ret            
                






def doRecycleItem(userId, clientId, itemId, count):
    ret = {"code": 0}
    kindId = "item:%d" % itemId
    itemKind = hallitem.itemSystem.findItemKind(itemId)
    if not itemKind:
        ret["code"] = 2
    else:
        recyclePriceChip = itemKind.recyclePriceChip
        if recyclePriceChip == 0:
            ret["code"] =  3  
        else:
            userAssets = hallitem.itemSystem.loadUserAssets(userId)
            assetTuple = userAssets.consumeAsset(FISH_GAMEID, kindId, count,
                                             int(time.time()),
                                             "FISH_RECYCLE_ITEM_CONSUME", 0)
            
            if assetTuple[1] < count:
                ret["code"] = 1
            else:
                ud = []
                items = []
                items.append({"name":kindId, "count":assetTuple[2]})
                _delta, finalChip = userchip.incrChip(userId, FISH_GAMEID, recyclePriceChip*count, 0,
                        "FISH_RECYCLE_ITEM_GAIN", 0, clientId)                                 
                ud.append({"name":"user:chip", "count":finalChip})
                changed = {}
                changed["ud"] = ud
                changed["items"] = items   
                change_notify.changeNotify(userId, FISH_GAMEID, changed) 
                ret["gain"] = {"chip": recyclePriceChip*count}            
    return ret            
                


    




















                
                
    