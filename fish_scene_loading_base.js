/**
 * Created by tuyou on 2016/11/7.
 */

/**
 * 场景切换Loading基类
 */
fish.SceneLoadingBase = cc.Node.extend({

    ctor: function (targetScene, res) {
        this._super();
        this.targetScene = targetScene;
        this.res = res;

        this.loading = new fish.SceneLoading();
        this.addChild(this.loading);
    },

    onEnter: function () {
        this._super();

        // load resources
        this.scheduleOnce(this._loadRes, 0.2);
    },

    onExit: function () {
        this._super();
        cc.sys.garbageCollect();
    },

    /**
     * @private
     */
    _loadRes: function () {
        // load res
        var option = {
            trigger: this._onLoadResProgress,
            triggerTarget: this,
            cb: this._onLoadResFinish,
            cbTarget: this
        };
        cc.loader.load(this.res, option);
    },

    /**
     * @private
     */
    _onLoadResProgress: function (object, total, index) {
        this.loading.refresh(index / total);
    },

    /**
     * @private
     */
    _onLoadResFinish: function (err, array) {
        this.loading.refresh(1);
        fish.evtCenter.trigger(fish.evts.EVT_SWITCH_SCENE, this.targetScene);
        this.removeFromParent();
    }
});