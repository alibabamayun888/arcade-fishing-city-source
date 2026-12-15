/**
 * Created by tuyou on 2016/11/7.
 */

/**
 * 大厅界面 -> 水浒传小游戏
 */
fish.SceneLobbyToShz = fish.SceneLoadingBase.extend({
    ctor: function () {
        if (!fish.shz_module_loaded) {
            cc.loader.loadJs('games/fish/shz/script/shz.js');
            fish.shz_module_loaded = true;
        }
        this._super(shz.Scene, [
            'games/fish/shz/img/atlas/type.plist',
            'games/fish/shz/img/atlas/shz_view.plist',
            'games/fish/shz/img/atlas/winning_lines.plist',
            'games/fish/shz/img/atlas/dragon.plist'
        ]);
    }
});
