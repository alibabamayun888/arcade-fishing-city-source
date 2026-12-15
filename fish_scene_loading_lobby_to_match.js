/**
 * Created by Administrator on 2016/12/16.
 */
/**
 * 大厅界面 -> 游戏界面
 */
fish.SceneLobbyToMatch = fish.SceneLoadingBase.extend({
    ctor: function () {
        this._super(fish.SceneMatch, [
            'games/fish/fish/img/fish/fish_1101.plist',
            'games/fish/fish/img/fish/fish_1102.plist',
            'games/fish/fish/img/fish/fish_1103.plist',
            'games/fish/fish/img/fish/fish_1104.plist',
            'games/fish/fish/img/fish/fish_1105.plist',
            'games/fish/fish/img/fish/fish_1106.plist',
            'games/fish/fish/img/fish/fish_1107.plist',
            'games/fish/fish/img/fish/fish_1108.plist',
            'games/fish/fish/img/fish/fish_1109.plist',
            'games/fish/fish/img/fish/fish_1110.plist',
            'games/fish/fish/img/fish/fish_1111.plist',
            'games/fish/fish/img/fish/fish_1112.plist',
            'games/fish/fish/img/fish/fish_1113.plist',
            'games/fish/fish/img/fish/fish_1114.plist',
            'games/fish/fish/img/fish/fish_1115.plist',
            'games/fish/fish/img/fish/fish_1116.plist',
            'games/fish/fish/img/fish/fish_1117.plist',
            'games/fish/fish/img/fish/fish_1118.plist',
            'games/fish/fish/img/fish/fish_1119.plist',
            'games/fish/fish/img/fish/fish_1120.plist',
            'games/fish/fish/img/fish/fish_1121.plist',
            'games/fish/fish/img/fish/fish_1203.plist',
            'games/fish/fish/img/fish/fish_1204.plist',
            'games/fish/fish/img/fish/fish_1206.plist',
            'games/fish/fish/img/fish/fish_1208.plist',
            'games/fish/fish/img/fish/fish_1209.plist',
            'games/fish/fish/img/fish/fish_1210.plist'
        ]);
    },

    onEnter: function () {
        this._super();
        xmen.SDKInterfaceManager.clickStat('click_table_start', fish.ME.userId.toString());
    },

    onExit: function () {
        this._super();
        xmen.SDKInterfaceManager.clickStat('click_table_end', fish.ME.userId.toString());
    }
});