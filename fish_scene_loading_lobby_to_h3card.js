/**
 * Created by xmen on 2016/11/7.
 */

/**
 * 大厅界面 -> 红黑大战界面
 */
fish.SceneLobbyToH3Card = fish.SceneLoadingBase.extend({
    ctor: function () {
        if (!fish.h3card_module_loaded) {
            cc.loader.loadJs('games/fish/h3card/script/h3card.js');
            fish.h3card_module_loaded = true;
        }
        this._super(h3card.Scene, []);
    }
});
