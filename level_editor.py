import bpy
import math

# ブレンダーに登録するアドオン情報
bl_info = {
    "name":"レベルエディタ",
    "author":"Taro Kamata",
    "version":(1,0),
    "blender":(3,3,1),
    "location":"",
    "description":"レベルエディタ",
    "warning":"",
    "wiki_url":"",
    "tracker_url":"",
    "category":"Object"
}

# # テスト項目描画
# def draw_menu_manual(self, context):
#     self.layout.operator("wm.url_open_preset", text="Manual", icon="HELP")

# オペレータ 頂点を伸ばす
class MYADDON_OT_stretch_vertex(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_stretch_vertex"
    bl_label = "頂点を伸ばす"
    bl_description = "頂点座標を引っ張って伸ばす"
    bl_options = {'REGISTER','UNDO'}

    # メニューを実行したときに呼ばれるコールバック関数
    def execute(self, context):
        bpy.data.objects["Cube"].data.vertices[0].co.x += 1.0
        print("頂点を伸ばした")

        # オペレータの命令終了を通知
        return {'FINISHED'}

# オペレータ ICO球を追加
class MYADDON_OT_create_ico_sphere(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_create_ico_sphere"
    bl_label = "ICO球を追加"
    bl_description = "ICO球を追加する"
    bl_options = {'REGISTER','UNDO'}

    # メニューを実行したときに呼ばれるコールバック関数
    def execute(self, context):
        bpy.ops.mesh.primitive_ico_sphere_add()
        print("ICO球を追加した")

        # オペレータの命令終了を通知
        return {'FINISHED'}

# オペレータシーン出力
class MYADDON_OT_export_scene(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_export_scene"
    bl_label = "シーン出力"
    bl_description = "シーン情報をexportします"

    # メニューを実行したときに呼ばれるコールバック関数
    def execute(self, context):

        print("シーン情報をexportします")

        # シーン内の全オブジェクトについて
        for object in bpy.context.scene.objects:
            print(object.type + " - " + object.name)

            # ローカルトランスフォームから平行移動、回転、スケールを取得
            trans, rot, scale = object.matrix_local.decompose()
            #　回転をQuaternionからEulerに変換
            rot = rot.to_euler()
            # ラジアンから度数法に変換
            rot.x = math.degrees(rot.x)
            rot.y = math.degrees(rot.y)
            rot.z = math.degrees(rot.z)
            # 取得した情報を表示
            print("Trans(%f, %f, %f)" % (trans.x, trans.y, trans.z))
            print("Rot(%f, %f, %f)" % (rot.x, rot.y, rot.z))
            print("Scale(%f, %f, %f)" % (scale.x, scale.y, scale.z))
            # 親オブジェクトの名前を表示
            if object.parent:
                print("Parent: " + object.parent.name)
            print()

        print("シーン情報をexportしました")
        self.report({'INFO'}, "シーン情報をexportしました")

        return {'FINISHED'}

# トップバーの拡張メニュー
class TOPBAR_MT_my_menu(bpy.types.Menu):
    # Blenderがクラスを識別するためのID
    bl_idname = "TOPBAR_MT_my_menu"
    # メニューのラベルとして表示される名前
    bl_label = "My Menus"
    # 著者表示用の文字列
    bl_description = "拡張メニュー by " + bl_info["author"]

    # サブメニューの描画
    def draw(self,context):

        # トップバーのエディターメニューに項目を追加
        self.layout.operator(MYADDON_OT_stretch_vertex.bl_idname,text = MYADDON_OT_stretch_vertex.bl_label)
        self.layout.operator(MYADDON_OT_create_ico_sphere.bl_idname,text = MYADDON_OT_create_ico_sphere.bl_label)
        self.layout.operator(MYADDON_OT_export_scene.bl_idname,text = MYADDON_OT_export_scene.bl_label)

    # 既存のメニューにサブメニューを追加
    def submenu(self, context):

        # ID指定でサブメニューを追加
        self.layout.menu(TOPBAR_MT_my_menu.bl_idname)

# Blenderにクラスを登録
classes=(
    MYADDON_OT_stretch_vertex,
    MYADDON_OT_create_ico_sphere,
    MYADDON_OT_export_scene,
    TOPBAR_MT_my_menu,
)

# Add-on有効時コールバック
def register():
    # Blenderにクラスを登録
    for cls in classes:
        bpy.utils.register_class(cls)
    
    # メニューに項目を追加
    bpy.types.TOPBAR_MT_editor_menus.append(TOPBAR_MT_my_menu.submenu)
    print("レベルエディタが有効化")

# Add-on無効時コールバック
def unregister():
    bpy.types.TOPBAR_MT_editor_menus.remove(TOPBAR_MT_my_menu.submenu)
  
    for cls in classes:
        bpy.utils.unregister_class(cls)
        
    print("レベルエディタが無効化")


# テスト実行用コード
if __name__ == "__main__":
    register()