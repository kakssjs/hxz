## 线索图鉴系统
## - clue_popup：解锁线索时的右上角卡片弹出
## - clue_gallery：主菜单/游戏中可查看的全量线索图鉴
## 卡片素材来自根目录的人物暗底立像与场景渲染图（见 素材对照表.md 及其勘误说明）。

init python:
    def gallery_card_image(key):
        """按线索 key 返回卡片图路径（无图卡返回 None）"""
        for _act, k, _name, img in gallery_items:
            if k == key:
                return img
        return None

    def gallery_split_items():
        """把 gallery_items 按幕分组，返回 [(幕名, [(key, name, img), ...])]"""
        order = []
        groups = {}
        for act, k, name, img in gallery_items:
            if act not in groups:
                groups[act] = []
                order.append(act)
            groups[act].append((k, name, img))
        return [(a, groups[a]) for a in order]

## (幕, 线索key, 显示名, 卡片图)——道具图来自 道具/ 17 张卡（2026-11-29 接入）
define gallery_items = [
    ("第一幕　听乐", "zuoci_zunbei",         "同榻尊卑",           "images/props/neiqin_chuang.jpg"),
    ("第一幕　听乐", "liexi_qinshu",         "列席亲疏",           "images/props/dengguayi.jpg"),
    ("第一幕　听乐", "qujing_pipa",          "曲颈琵琶",           "images/props/pipa.jpg"),
    ("第一幕　听乐", "paiban",               "檀木拍板",           "images/props/paiban.jpg"),
    ("第一幕　听乐", "pingfeng_zhangmu",     "屏风障目",           "images/props/pingfeng.jpg"),
    ("第一幕　听乐", "zhuzi_wenwan",         "注子温碗与茶盏",     "images/props/zhuzi_wenwan.jpg"),
    ("第一幕　听乐", "neiqin_bianjie",       "内寝边界",           "images/props/neiqin_chuang.jpg"),
    ("第一幕　听乐", "jiegu",                "红漆羯鼓",           "images/props/jiegu.jpg"),
    ("第一幕　听乐", "xin_yi_hua",           "辛夷花与花囊",       "images/props/xinyi.jpg"),
    ("第一幕　听乐", "hongxingyu_langcan",   "红鲱鱼初筛：郎粲",  "images/props/tuanfan.jpg"),
    ("第一幕　听乐", "zengcuo_huashi",       "赠错花识",           "images/props/wuming_hua.jpg"),
    ("第一幕　听乐", "fanpao_huatou",        "反抛话头",           "images/props/wuming_hua.jpg"),
    ("第一幕　听乐", "hongxingyu_chenzhiyong", "红鲱鱼初筛：陈致雍", "images/props/qiuju.jpg"),
    ("第一幕　听乐", "yueqi_yinhua",         "乐器引话",           "images/props/paiban.jpg"),
    ("第一幕　听乐", "liji_yanshen",         "李姬视线",           "images/props/youlan_lianhua.jpg"),
    ("第一幕　听乐", "fanhua_tingzhe",       "反话听者（前置）",   "images/props/hongmei.jpg"),
    ("第一幕　听乐", "han_dangzhu",          "韩公两声没有",       "images/props/hongmei.jpg"),
    ("第一幕　听乐", "bukan_wu_de_ren_pre",  "不看舞的人（前置）", "images/props/wuming_hua.jpg"),

    ("第二幕　观舞", "ziwu_yujing",          "自污语境",           "images/props/jiegu.jpg"),
    ("第二幕　观舞", "liuyao",               "六幺舞",             "images/props/tuanfan.jpg"),
    ("第二幕　观舞", "wuzhe_huiwang",        "舞者回望",           "images/props/tuanfan.jpg"),
    ("第二幕　观舞", "gaoxing_zuoju",        "高型坐具",           "images/props/dengguayi.jpg"),
    ("第二幕　观舞", "bukan_wu_de_ren",      "不看舞的人",         "images/props/wuming_hua.jpg"),
    ("第二幕　观舞", "deming_yiqu",          "德明已去",           "images/props/huangshan_mutou.jpg"),
    ("第二幕　观舞", "chushi_feijietou",     "出世非接头",         "images/props/huangshan_mutou.jpg"),
    ("第二幕　观舞", "fanhua_huzheng",       "反话互证",           "images/props/wuming_hua.jpg"),
    ("第二幕　观舞", "cunyi_biaoji",         "存疑标记",           "images/props/wuming_hua.jpg"),
    ("第二幕　观舞", "shuya_liuyi",          "舒雅留意",           "images/props/qiuju.jpg"),
    ("第二幕　观舞", "lijiaming_zhi_zhuxian", "李家明指认",        "images/props/paiban.jpg"),

    ("第三幕　暂歇", "neiqin_bianjie3",      "内寝边界（暂歇）",   "images/props/neiqin_chuang.jpg"),
    ("第三幕　暂歇", "chazhan3",             "茶盏（暂歇）",       "images/props/zhuzi_wenwan.jpg"),
    ("第三幕　暂歇", "xiudi_zhijiao",        "袖底纸角",           "images/props/miji.jpg"),
    ("第三幕　暂歇", "miji_dizheng",         "第三证　袖中密笺",  "images/props/miji.jpg"),
    ("第三幕　暂歇", "lixi_youji",           "离席有记",           "images/props/paiban.jpg"),
    ("第三幕　暂歇", "shuya_danren",         "舒雅挡人",           "images/props/qiuju.jpg"),

    ("第四幕　清吹", "sheng_yu_chouche",     "笙与筹策",           "images/props/sheng_chouche.jpg"),
    ("第四幕　清吹", "pinghou_zhiyu",        "屏后之语",           "images/props/pingfeng.jpg"),
    ("第四幕　清吹", "zhuxian_xinxu",        "朱铣心虚",           "images/props/wuming_hua.jpg"),
    ("第四幕　清吹", "han_gong_si_zhi",      "韩公似知",           "images/props/hongmei.jpg"),
]

define gallery_total = len(gallery_items)

################################################################################
## 解锁弹卡：道具图带特效弹出（放大浮现 + 金光描边闪烁），停顿后收回
################################################################################

## 弹卡整体动效：缩放浮现 -> 停顿 -> 收回消失
transform clue_popup_tf:
    xalign 0.5
    yalign 0.5
    alpha 0.0
    zoom 0.6
    parallel:
        easein 0.28 alpha 1.0
    parallel:
        easein 0.28 zoom 1.0
    block:
        pause 1.6
        easeout 0.35 alpha 0.0 zoom 1.12

## 卡面金光呼吸（内框发光感）
transform clue_shine:
    block:
        ease 0.8 alpha 0.35
        ease 0.8 alpha 0.9
        repeat

## 背后放射光晕：淡入并缓慢旋转
transform clue_halo:
    alpha 0.0
    easein 0.4 alpha 0.55
    block:
        rotate 0
        linear 6.0 rotate 30
        repeat

screen clue_popup(label_text, img=None):
    zorder 150

    ## 背景压暗，聚焦道具
    add Solid("#000000b8")

    ## 金色放射光晕（仅当有道具图时）
    if img and img != "__miji__":
        add "images/ui/clue_halo.png" at clue_halo xalign 0.5 yalign 0.5 zoom 1.4

    frame:
        at clue_popup_tf
        style "clue_popup_frame"

        vbox:
            spacing 10
            yalign 0.5

            if img and img != "__miji__":
                ## 道具图卡：大图 + 金光内框
                frame:
                    style "clue_card_frame"
                    add Transform(img, xysize=(300, 400), fit="contain")

                    ## 金光描边层（呼吸闪烁）
                    frame:
                        at clue_shine
                        style "clue_card_shine"

                text label_text:
                    style "clue_popup_name"

            elif img == "__miji__":
                frame:
                    style "clue_card_frame"
                    add Transform("images/props/miji.jpg", xysize=(300, 400), fit="contain")
                    frame:
                        at clue_shine
                        style "clue_card_shine"

                text label_text:
                    style "clue_popup_name"

            else:
                ## 无图线索：墨卡样式
                frame:
                    style "clue_card_frame"
                    fixed:
                        xysize (300, 400)
                        frame:
                            style "gallery_ink_card"
                            text label_text:
                                style "gallery_ink_text"
                text "解锁线索":
                    style "clue_popup_kicker"

            text "轻点任意处继续":
                style "clue_popup_hint"

    ## 点击任意位置立即收回（提前结束停顿）
    key "dismiss" action Hide("clue_popup")
    button:
        background None
        hover_background None
        xfill True
        yfill True
        action Hide("clue_popup")


style clue_popup_frame is default:
    background None
    padding (0, 0, 0, 0)

## 道具卡外框（漆底金边）
style clue_card_frame is default:
    background Solid("#12140fe8")
    padding (14, 14, 14, 14)

## 金光描边层：呼吸闪烁的半透明金框
style clue_card_shine is default:
    background Frame("#c9a45c66", 6, 6, 6, 6)
    xfill True
    yfill True

style clue_popup_kicker is default:
    size 15
    color "#a8894f"
    xalign 0.5

style clue_popup_name is default:
    size 28
    color "#f2e6c8"
    xalign 0.5
    outlines [(1, "#000000aa", 0, 1)]

style clue_popup_hint is default:
    size 15
    color "#8d8168"
    xalign 0.5

################################################################################
## 线索图鉴界面
################################################################################

screen clue_gallery():
    tag menu

    use game_menu("线索图鉴", scroll="viewport"):

        style_prefix "gallery"

        vbox:
            spacing 18

            $ got = len(store.clue_order)
            text "已录得 [got] / [gallery_total] 条线索。露相后已得线索保留，重入时继续有效。":
                style "gallery_hint"

            for act_name, items in gallery_split_items():
                label act_name

                $ cols = 4
                $ rows = (len(items) + cols - 1) // cols
                grid cols rows:
                    style_prefix "gallery"
                    xfill True
                    spacing 14

                    for k, name, img in items:
                        $ has = store.has_clue(k)
                        vbox:
                            spacing 6

                            fixed:
                                xysize (250, 210)

                                if has and img:
                                    add Transform(img, xysize=(250, 210), fit="contain")

                                elif has:
                                    ## 无图的口供线索：墨卡
                                    frame:
                                        style "gallery_ink_card"
                                        text name:
                                            style "gallery_ink_text"

                                else:
                                    frame:
                                        style "gallery_locked_card"
                                        text "？":
                                            style "gallery_locked_text"

                            if has:
                                text name:
                                    style "gallery_name"
                            else:
                                text "未录得":
                                    style "gallery_locked_name"

            label "结局收集"

            grid 3 1:
                xfill True
                spacing 14

                for k, name, desc in [("zhiji", "画中知己", "物证话证俱全，全程未露相。\n韩熙载亲送出府——一夜心照不宣。"), ("tuoshen", "带图而归", "证据不全，靠机变混出府门。\n交得了差，定不了案。"), ("bailu", "夜宴之囚", "露相太多或两手空空。\n强制失败——从头再来。")]:
                    $ got_end = persistent.endings_seen.get(k, False)
                    vbox:
                        spacing 6

                        fixed:
                            xysize (250, 120)

                            if got_end:
                                frame:
                                    style "gallery_ink_card"
                                    text desc:
                                        style "gallery_ink_text"

                            else:
                                frame:
                                    style "gallery_locked_card"
                                    text "？":
                                        style "gallery_locked_text"

                        if got_end:
                            text name:
                                style "gallery_name"
                        else:
                            text "未达成":
                                style "gallery_locked_name"

style gallery_label is gui_label
style gallery_label_text is gui_label_text

style gallery_label_text:
    size 26
    color "#d3aa6a"

style gallery_hint is default:
    size 20
    color "#b0a381"

style gallery_name is default:
    size 18
    color "#e5d8b8"
    xalign 0.5

style gallery_locked_name is default:
    size 18
    color "#5d5645"
    xalign 0.5

style gallery_ink_card is default:
    background Solid("#171a15f2")
    xfill True
    yfill True
    padding (12, 12, 12, 12)

style gallery_ink_text is default:
    size 20
    color "#d9cba6"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style gallery_locked_card is default:
    background Solid("#0e100dd8")
    xfill True
    yfill True
    padding (12, 12, 12, 12)

style gallery_locked_text is default:
    size 30
    color "#4a4436"
    xalign 0.5
    yalign 0.5

style miji_card is default:
    background Solid("#e9dcbc")
    xfill True
    yfill True
    padding (14, 12, 14, 12)

style miji_card_text is default:
    size 17
    color "#3a2c1c"
    xalign 0.5
    yalign 0.5
    text_align 0.5
    layout "subtitle"
