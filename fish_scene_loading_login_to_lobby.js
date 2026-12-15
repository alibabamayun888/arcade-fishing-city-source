/**
 * Created by xmen on 2016/6/22.
 */

/**
 * 初始界面 -> 大厅界面
 */
fish.SceneLoginToLobby = fish.SceneLoadingBase.extend({

    ctor: function () {
        this._super(fish.SceneLobby, []);
        this.resLoaded = false;
        this.gotUserInfo = false;
        this.gotGameData = false;
        this.gotRoomList = false;
        this.gotMatchList = false;
    },

    onEnter: function () {
        this._super();
        fish.model.guide.isBenin2Lobby = true;          //表示重新登录的状态

        fish.evtCenter.listen(fish.evts.EVT_RECV_USER_INFO, this.onEventRecvUserInfo, this);
        fish.evtCenter.listen(fish.evts.EVT_RECV_GAME_DATA, this.onEventRecvGameData, this);
        fish.evtCenter.listen(fish.evts.EVT_RECV_ROOM_LIST, this.onEventRecvRoomList, this);
        fish.evtCenter.listen(fish.evts.EVT_RECV_MATCH_LIST, this.onEventRecvMatchList, this);

        fish.evtCenter.listen(xmen.EventType.TCP_ERROR, this.onEventSocketError, this);
        fish.evtCenter.listen(xmen.EventType.TCP_CLOSE, this.onEventSocketError, this);

        this._bindUser();
        // this.onEventRecvUserInfo();
        // this._requestLobbyData();
        // fish.evtCenter.trigger(fish.evts.EVT_SWITCH_SCENE, fish.SceneLobby);
        // this.removeFromParent();
    },

    onEventRecvUserInfo: function (result) {
        this.gotUserInfo = true;
        this._requestLobbyData();
    },

    onEventRecvGameData: function () {
        this.gotGameData = true;
        this._checkFinish();
    },

    onEventRecvRoomList: function () {
        this.gotRoomList = true;
        this._checkFinish();
    },

    onEventRecvMatchList: function () {
        this.gotMatchList = true;
        this._checkFinish();
    },

    onEventSocketError: function () {
        fish.evtCenter.trigger(fish.evts.EVT_MSG_BOX, '网络链接已断开，请重新登录', this._relogin, this);
    },

    /**
     * 网络链接已断开，请重新登录
     * @private
     */
    _relogin: function () {
        cc.director.runScene(new update.UpdateScene());
    },

    /**
     * @private
     */
    _onLoadResFinish: function (err, array) {
        this.loading.refresh(1);
        this.resLoaded = true;
        this._checkFinish();
    },

    /**
     * @private
     */
    _bindUser: function () {
        // send: bind_user
        var pkg = {
            cmd: fish.msgs.CMD_BIND_USER,
            params: {
                gameId: 9999,
                clientId: fish.AccountInfo.clientId,
                userId: fish.ME.userId,
                authorCode: fish.AccountInfo.authorCode
            }
        };
        fish.tcp.send(pkg);
        xmen.SDKInterfaceManager.clickStat('click_bindUser_start', '');
    },

    /**
     * @private
     */
    _requestLobbyData: function () {
        cc.log("_requestLobbyData")
        if (fish.model.bindUserFlag) {
            xmen.SDKInterfaceManager.clickStat('click_bindUser_end', '');
            fish.model.bindUserFlag = false;
        }
        xmen.SDKInterfaceManager.clickStat('click_lobby_start', '');

        //请求比赛列表
        pkg = {
            cmd: fish.msgs.CMD_GAME,
            params: {
                action: 'match_list',
                userId: fish.ME.userId,
                gameId: 28,
                clientId: fish.AccountInfo.clientId
            }
        };
        fish.tcp.send(pkg);
    },

    /**
     * @private
     */
    _checkFinish: function () {
        cc.log("checkFinish", this.resLoaded, this.gotGameData, this.gotRoomList, this.gotMatchList)
        if (this.resLoaded && this.gotGameData && this.gotRoomList && this.gotMatchList) {
            var userId = fish.ME.userId;
            xmen.SDKInterfaceManager.clickStat('click_lobby_end', userId.toString());
            xmen.SDKInterfaceManager.clickStat('click_games_end', userId.toString());

            fish.evtCenter.trigger(fish.evts.EVT_SWITCH_SCENE, fish.SceneLobby);
            this.removeFromParent();
        }
    }

});
