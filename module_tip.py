# -*- coding=utf-8 -*-
'''
Created on 2016年9月18日

@author: liaoxx
'''


from fish.game import TGFish
from fish.entity.event import GunUpEvent
from fish.entity import activity 
from hall.entity import hallmoduletip
from poker.entity.events.tyevent import ModuleTipEvent
from hall.entity.hallconf import HALL_GAMEID
from fish.entity.config import FISH_GAMEID
from fish.entity import config as fishConfig

def init():
    TGFish.getEventBus().subscribe(GunUpEvent, _dealGunUpEvent)

def _dealGunUpEvent(event):
    userId = event.userId
    gunId = event.gunId 
    if activity.hasNewGunUpReward(userId, gunId):
        hallmoduletip.sendModuleTipEvent(userId, HALL_GAMEID, "actGup", 1)

    o = activity.FriendInvite()
    inviteInfo = o.getInfo(event.userId)
    gunlevel = fishConfig.getWeaponConf(event.gunId).get('costChip', 10000)
    if inviteInfo['inviterId'] > 0:
        o.addReward(inviteInfo['inviterId'], 'level', event.userId, level=gunlevel)
 


