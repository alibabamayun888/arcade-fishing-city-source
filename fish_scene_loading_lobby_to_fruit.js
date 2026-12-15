/**
 * Created by xmen on 2016/8/19.
 */

/**
 * 大厅界面 -> 水果界面
 */
fish.SceneLobbyToFruit = fish.SceneLoadingBase.extend({
    ctor: function () {
        if (!fish.fruit_module_loaded) {
            cc.loader.loadJs('games/fish/fruit/script/fruit.js');
            fish.fruit_module_loaded = true;
        }
        this._super(fruit.Scene, ['games/fish/fruit/img/atlas/fruit_8888.plist']);
    }
});
