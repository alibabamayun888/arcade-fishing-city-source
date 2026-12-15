# -*- coding=utf-8 -*-
'''
Created on 2016年2月29日

@author: liaoxx
'''
from poker.entity.events.tyevent import UserEvent, ModuleTipEvent
import time

 

class CatchEvent(UserEvent):
    def __init__(self, userId, gameId, fishId, player = None):
        super(CatchEvent, self).__init__(userId, gameId)
        self.fishId = fishId
        self.player = player
        
        
class TableCheckinEvent(UserEvent):
    def __init__(self, userId, gameId, player):
        super(TableCheckinEvent, self).__init__(userId, gameId)
        self.player = player
        
        
class TableChargeEvent(UserEvent):
    def __init__(self, userId, gameId, player):
        super(TableChargeEvent, self).__init__(userId, gameId)
        self.player = player 
        
        
class GunUpEvent(UserEvent):
    def __init__(self, userId, gameId, gunId):
        super(GunUpEvent, self).__init__(userId, gameId)
        self.gunId = gunId
        
        
class LeaveTableEvent(UserEvent):
    def __init__(self, userId, gameId, roomId, tableId, seatId, enterTime = 0):
        super(LeaveTableEvent, self).__init__(userId, gameId)
        self.roomId = roomId
        self.tableId = tableId
        self.seatId = seatId
        if enterTime:
            self.gameTime = int(time.time() - enterTime)/60
        else:
            self.gameTime = 0 

        
class ChipChangeEvent(UserEvent):
    def __init__(self, userId, gameId, delta, final):
        super(ChipChangeEvent, self).__init__(userId, gameId)
        self.delta = delta
        self.final = final
        
                
class CheckinEvent(UserEvent):
    def __init__(self, userId, gameId):
        super(CheckinEvent, self).__init__(userId, gameId)









        
class FinishMatchEvent(UserEvent):
    def __init__(self, userId, gameId, matchType, matchInstId, score, player = None):
        super(FinishMatchEvent, self).__init__(userId, gameId)
        self.matchInstId = matchInstId
        self.score = score
        self.matchType = matchType
        self.player = player
        
class WinCmpttTaskEvent(UserEvent):
    def __init__(self, userId, gameId, roomId, tableId, player = None):
        super(WinCmpttTaskEvent, self).__init__(userId, gameId)
        self.roomId = roomId
        self.tableId = tableId
        self.player = player
        
class UseItemEvent(UserEvent):
    def __init__(self, userId, gameId, player = None, itemId=None):
        super(UseItemEvent, self).__init__(userId, gameId)
        self.player = player
        self.itemId = itemId
        
                
class UseDiamondEvent(UserEvent):
    def __init__(self, userId, gameId, count, player = None):
        super(UseDiamondEvent, self).__init__(userId, gameId)
        self.count = count
        self.player = player
      
                
class LotteryEvent(UserEvent):
    def __init__(self, userId, gameId, player = None):
        super(LotteryEvent, self).__init__(userId, gameId)
        self.player = player

                
class ActiveExpressionEvent(UserEvent):
    def __init__(self, userId, gameId, roomId, tableId, player = None):
        super(ActiveExpressionEvent, self).__init__(userId, gameId)
        self.roomId = roomId
        self.tableId = tableId
        self.player = player
        
        
class GetMiniGameCardEvent(UserEvent):
    def __init__(self, userId, gameId, player = None):
        super(GetMiniGameCardEvent, self).__init__(userId, gameId)
        self.player = player

        
class GameTimeEvent(UserEvent):
    def __init__(self, userId, gameId, roomId, tableId, gameTime, player = None):
        super(GameTimeEvent, self).__init__(userId, gameId)
        self.roomId = roomId
        self.tableId = tableId
        self.gameTime = gameTime
        self.player = player
         

class DailyInviteEvent(UserEvent):
    def __init__(self, userId, gameId, player = None):
        super(DailyInviteEvent, self).__init__(userId, gameId)
        self.player = player
        
        
        
        
        
        
        
        
        
        
                
        
        
        
        