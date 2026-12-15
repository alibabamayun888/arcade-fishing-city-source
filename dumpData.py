# -*- coding=utf-8 -*-
'''
Created on 2016年7月1日

@author: liaoxx
'''
from freetime.core.timer import FTTimer
from poker.entity.configure import gdata
from freetime.core.tasklet import FTTasklet
from poker.entity.dao import daobase
from fish.entity.config import FISH_GAMEID
from freetime.util import log as ftlog
from poker.protocol import router
from freetime.entity.msg import MsgPack
import copy, json, time
from fish.servers.util.rpc import user_rpc
from fish.entity import util

    
_inited = False
_shadowRoomIds = []
_dumpRoomIds = []
_nowState = 0
_nowRoomIdIndex = -1
_startTime = ""
_reStartLedTimeLong = 300


def setTimer(secs):
    FTTimer(secs, getState)
    
    
def startDumpTimer():
    global _reStartLedTimeLong
    for i in range(int(_reStartLedTimeLong/30)):
        FTTimer(i * 30, sendRestartLed)
    FTTimer(_reStartLedTimeLong, notifyDumpData)
    
def sendRestartLed():
    global _startTime
    msg = {
            "action":"severRestart",
            "params":{"startTime": _startTime, "takeMinutes": 20}            
           }
    user_rpc.sendLed(FISH_GAMEID, json.dumps(msg), 1, "hall28")

    
    
def getState():
    global _nowState, _nowRoomIdIndex, _shadowRoomIds, _dumpRoomIds, _startTime
    flag, roomNum, roomIds = daobase.executeMixCmd("hmget", "FISH_STARTUP_MANAGER", "state", "roomNum", "roomIds")
    ftlog.info("fish dumpData getState:", flag, roomNum, roomIds)
    
    if flag == 1:
        _nowState = 1   
        if roomNum == -1:
            _dumpRoomIds = copy.deepcopy(_shadowRoomIds)
        else:
            _dumpRoomIds = json.loads(roomIds)
            
        _nowRoomIdIndex = 0   
        _startTime = util.timeStampToStr(int(time.time()) + _reStartLedTimeLong, "%H:%M:%S")
        startDumpTimer()
    else:
        setTimer(5)
        
def notifyDumpData():
    global _nowRoomIdIndex, _dumpRoomIds

    shadowRoomId = _dumpRoomIds[_nowRoomIdIndex]
    message = MsgPack()
    message.setCmd('fish_dumpData_notify')
    message.setParam('gameId', FISH_GAMEID)
    message.setParam('roomId', shadowRoomId)
    router.sendTableServer(message, shadowRoomId) 
    ftlog.info("fish_dumpData_notify", shadowRoomId) 
    
def gtServerDumpEndReport(roomId): 
    global _dumpRoomIds, _nowRoomIdIndex
    ftlog.info("gtServerDumpEndReport", roomId)
    if roomId == _dumpRoomIds[_nowRoomIdIndex]:
        if _nowRoomIdIndex < len(_dumpRoomIds) - 1:
            _nowRoomIdIndex += 1
            notifyDumpData()
        else:
            endDumpData()
    else:
        ftlog.info("not expected, now expected:", _dumpRoomIds[_nowRoomIdIndex])
      
        
        
        

def endDumpData():
    daobase.executeMixCmd("hset", "FISH_STARTUP_MANAGER", "state", 0)
    ftlog.info("fish start up dumpData end")
    getState()
    

        
def _initialize(isCenter):
    global _inited
    global _shadowRoomIds
    if not _inited:
        if isCenter:
            ftlog.info("fish dumpData _initialize............")
            bigRoomIds = gdata.gameIdBigRoomidsMap()[FISH_GAMEID]
            _shadowRoomIds = []
            for rid in bigRoomIds:
                ctlRoomId = rid * 10000 + 1000
                roomDef = gdata.roomIdDefineMap()[ctlRoomId]
                for shadowRid in roomDef.shadowRoomIds:
                    _shadowRoomIds.append(shadowRid) 
            setTimer(120)



def tableDumpData(msg, roomId):
    room = gdata.rooms()[roomId]
    for table in room.maptable.values():
        table.doTableCall(msg, 0, 0, "dump_data", None)
    ftlog.info("fish dumpData end", table.tableId)
    msg2 = MsgPack()
    msg2.setCmd('fish_dumpData_end_report')
    msg2.setParam('gameId', FISH_GAMEID)
    msg2.setParam('roomId0', roomId)      
    router.sendCenterServer(msg2, "fish.entity.dumpData")   

































