/**
 * Created by xmen on 2016/8/19.
 */

/**
 * 大厅界面 -> 小丑界面
 */
fish.SceneLobbyToClown = fish.SceneLoadingBase.extend({
    ctor: function () {
        if (!fish.clown_module_loaded) {
            cc.loader.loadJs('games/fish/clown/script/clown.js');
            fish.clown_module_loaded = true;
        }
        this._super(clown.Scene, ['games/fish/clown/img/atlas/clown_8888.plist']);
    }
});
