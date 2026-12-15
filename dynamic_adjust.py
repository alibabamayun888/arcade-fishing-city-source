# -*- coding=utf-8 -*-
'''
Created on 2016年8月3日

@author: liaoxx
'''

"""
gamedata:
dynamicAdjustWeekTotal
dynamicAdjustLeftBet
dynamicAdjustWeekStart

dynamicAdjustBenefitLeftBet

"""
from freetime.util import log as ftlog
from poker.entity.dao import daoconst, daobase, userdata, gamedata
from fish.entity.config import FISH_GAMEID
from fish.entity import util 
import time

MAX_WEEK_TOTAL = 2000000

def ajustEnergyOld(player, energy, costChip):
    if player.dynamicAdjustWeekTotal + costChip <= MAX_WEEK_TOTAL and\
        player.dynamicAdjustLeftBet - costChip >= 0:
        energy *= 2
        player.dynamicAdjustWeekTotal += costChip
        player.dynamicAdjustLeftBet -= costChip
        ftlog.debug("dynamicAdjust1 weapon energy:", energy, player.userId)
    else:
        from fish.table.timeframe_match_table import TimeFrameMatchTable
        if not isinstance(player.table, TimeFrameMatchTable):
            if player.dynamicAdjustBenefitLeftBet >= costChip:
                player.dynamicAdjustBenefitLeftBet -= costChip
                energy *= 2
                ftlog.debug("dynamicAdjust2 weapon energy:", energy, player.userId)
    
    return energy


def ajustEnergy(player, energy, costChip):
    from fish.table.timeframe_match_table import TimeFrameMatchTable
    if not isinstance(player.table, TimeFrameMatchTable):    
        if player.dynamicAdjustWeekTotal + costChip <= MAX_WEEK_TOTAL and\
            player.dynamicAdjustLeftBet - costChip >= 0:
            energy *= 2
            player.dynamicAdjustWeekTotal += costChip
            player.dynamicAdjustLeftBet -= costChip
            ftlog.debug("dynamicAdjust1 weapon energy:", energy, player.userId)
        else:
            if player.dynamicAdjustBenefitLeftBet >= costChip:
                player.dynamicAdjustBenefitLeftBet -= costChip
                energy *= 2
                ftlog.debug("dynamicAdjust2 weapon energy:", energy, player.userId)
    
    return energy


def refreshDynamicAdjustDataDaily(userId):
    dynamicAdjustWeekStart = gamedata.getGameAttr(userId, FISH_GAMEID, "dynamicAdjustWeekStart")
    nowWeekStart = util.getWeek1DateStr(int(time.time()))
    if not dynamicAdjustWeekStart or nowWeekStart > dynamicAdjustWeekStart:
        gamedata.setGameAttrs(userId, FISH_GAMEID, 
                              ["dynamicAdjustWeekStart", "dynamicAdjustWeekTotal"], 
                              [nowWeekStart, 0])
        ftlog.debug("refreshDynamicAdjustData", nowWeekStart, 0, userId)
    
    gamedata.setGameAttr(userId, FISH_GAMEID, "dynamicAdjustBenefitLeftBet", 0)
   

def addDynamicAdjustBet(userId, rmbs):
    addBetTotal = min(int(rmbs * 10000), MAX_WEEK_TOTAL)
    dynamicAdjustWeekTotal, dynamicAdjustLeftBet = gamedata.getGameAttrs(userId, 
                                                                        FISH_GAMEID, 
                                                                        ["dynamicAdjustWeekTotal",
                                                                        "dynamicAdjustLeftBet"])  
    if not dynamicAdjustWeekTotal:
        dynamicAdjustWeekTotal = 0
    if not dynamicAdjustLeftBet:
        dynamicAdjustLeftBet = 0
        
    addBetMax = MAX_WEEK_TOTAL - (dynamicAdjustWeekTotal + dynamicAdjustLeftBet)
    if addBetMax > 0:
        addBet = min(addBetTotal, addBetMax)
        gamedata.incrGameAttr(userId, FISH_GAMEID, "dynamicAdjustLeftBet", addBet)
        ftlog.debug("addDynamicAdjustBet:", addBet, userId)
    
        
def addDynamicAdjustBenefitBet(userId, benefits):
    ftlog.debug("addDynamicAdjustBenefitBet:", benefits)
    gamedata.setGameAttr(userId, FISH_GAMEID, "dynamicAdjustBenefitLeftBet", benefits)
















        
    
    
    

































