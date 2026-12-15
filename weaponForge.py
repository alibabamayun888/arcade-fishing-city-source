# -*- coding=utf-8 -*-
'''
Created on 2017年2月21日

@author: liaoxx
'''
import time, copy, random
from poker.entity.dao import daoconst, daobase, userdata, gamedata
from fish.entity import config
from hall.entity import hallitem 
from fish.entity import change_notify
from fish.entity.config import FISH_GAMEID


def doWeaponForge(userId, gameId, clientId, spar):
    code = 6
    presentSpar = 0
    upWeaponId = 0
    currentWeaponId = gamedata.getGameAttrInt(userId, gameId, "gunLevel")
    weaponMulti = config.getWeaponConf(currentWeaponId).get("multiple", 0)
    if weaponMulti < 1000:
        code = 6 
    else:            
        forgeConf = config.getWeaponForgeConf(currentWeaponId)
        if not forgeConf:
            code = 5
        else:
            consume = copy.deepcopy(forgeConf["consume"])
            if spar:
                consume.extend(forgeConf["gSpar"])
            nowTmp = int(time.time())
            userAssets = hallitem.itemSystem.loadUserAssets(userId)
            itemEnough = True
            for c in consume:
                itemId = c["name"]
                count = c["count"]
                if userAssets.balance(gameId, itemId, nowTmp) < count:
                    if itemId == "user:diamond":
                        code = 4
                    elif itemId == "item:13115":
                        code = 3
                    else:
                        code = 2
                    itemEnough = False
                    break
            if itemEnough:
                changedItems = []
                for c in consume:
                    itemId = c["name"]
                    count = c["count"]                    
                    retTuple = userAssets.consumeAsset(gameId, itemId, count, nowTmp, "WEAPON_FORGE", 0)
                    changedItems.append({"name": itemId, "count": retTuple[2]})
                if spar:
                    successProbb = 10000
                else:
                    successProbb = forgeConf["successRate"]                
                rint = random.randint(1, 10000)
                if rint <= successProbb:
                    code = 0
                    upWeaponId = forgeConf["unlock"]
                    gamedata.setGameAttr(userId, gameId, "gunLevel", upWeaponId)
                else:
                    code = 1
                    presentSpar = random.randint(5, 10)
                    retTuple = userAssets.addAsset(gameId, "item:13115", presentSpar, nowTmp, "WEAPON_FORGE", 0)
                    changedItems.append({"name": "item:13115", "count": retTuple[2]})
                change_notify.changeNotify(userId, gameId, {"items": changedItems}) 
                    
    return {"reason": code, "spar": presentSpar, "level": upWeaponId}
                
                
def doCrystalResolve(userId, gameId, clientId, itemId):
    code = 1
    getCount = 0
    nowTmp = int(time.time())    
    if itemId in [13111, 13112, 13113, 13114]:
        assetKindId = "item:%d" % itemId
        userAssets = hallitem.itemSystem.loadUserAssets(userId)    
        ownCount =  userAssets.balance(gameId, assetKindId, nowTmp)
        if ownCount >= 10:
            changedItems = []
            retTuple = userAssets.consumeAsset(gameId, assetKindId, 10, nowTmp, "CRYSTAL_RESOLVE", 0)
            changedItems.append({"name": assetKindId, "count": retTuple[2]})
            getCount = random.randint(1,2)
            retTuple = userAssets.addAsset(gameId, "item:13115", getCount, nowTmp, "CRYSTAL_RESOLVE", 0)
            changedItems.append({"name": "item:13115", "count": retTuple[2]})
            change_notify.changeNotify(userId, gameId, {"items": changedItems})
            code = 0
    return {"reason": code, "spar": getCount}


def getBigPrizeScoreAddition(gunLevel):
    return config.getWeaponForgeBigPrizeAddition(gunLevel)
    
    


































