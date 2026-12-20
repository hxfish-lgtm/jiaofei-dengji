#!/usr/bin/env python3
"""给网页版 index.html 增加「删除单条记录」入口（幂等，可重复执行）。"""
import io, sys

PATH = "index.html"


def main():
    with io.open(PATH, encoding="utf-8") as f:
        s = f.read()

    if "deleteRecord" in s:
        print("已经打过补丁，跳过")
        return 0

    # 1) 版本号
    s = s.replace("var APP_VER='v3.12';", "var APP_VER='v3.13';", 1)

    # 2) 编辑页底部加删除按钮（仅编辑已有记录时出现）
    old = "'<div class=\"g\"><div class=\"gt\">\u5907\u6ce8</div><textarea data-key=\"notes\" placeholder=\"\u53ef\u7559\u7a7a\">'+esc(r.notes)+'</textarea></div>'"
    old = old + ";"
    new = old[:-1] + "+(isNew?'':'<div class=\"g\"><button id=\"rowDelete\" style=\"width:100%;padding:13px;border-radius:12px;border:1px solid #FFD9D9;background:#FFF6F6;color:#D92D20;font-weight:600;font-size:15px;font-family:inherit\">\u5220\u9664\u8fd9\u6761\u8bb0\u5f55</button><div style=\"font-size:12px;color:var(--mu);text-align:center;margin-top:8px\">\u5220\u9664\u540e\u4e0d\u80fd\u6062\u590d\uff0c\u91cd\u8981\u6570\u636e\u8bf7\u5148\u5bfc\u51fa\u5907\u4efd</div></div>');"
    if old not in s:
        print("\u627e\u4e0d\u5230\u5907\u6ce8\u5757\uff0c\u653e\u5f03", file=sys.stderr)
        return 1
    s = s.replace(old, new, 1)

    # 3) 绑定删除事件
    anchor = "}})}" + chr(10) + "function saveEdit(){"
    if anchor not in s:
        print("\u627e\u4e0d\u5230 saveEdit \u951a\u70b9\uff0c\u653e\u5f03", file=sys.stderr)
        return 1
    s = s.replace(anchor, "}})" + chr(10) + " var db=$('rowDelete');if(db)db.onclick=function(){deleteRecord(r.id)}}" + chr(10) + "function saveEdit(){", 1)

    # 4) 删除函数
    old4 = "function closeEdit(){"
    new4 = ("function deleteRecord(id){var r=state.records.filter(function(x){return x.id===id})[0];if(!r)return;"
            "if(!confirm('\u5220\u9664\u300c'+(r.studentName||'\u672a\u586b\u5199\u59d3\u540d')+'\u300d\u8fd9\u6761\u8bb0\u5f55\uff1f\u5220\u9664\u540e\u4e0d\u80fd\u6062\u590d\u3002'))return;"
            "state.records=state.records.filter(function(x){return x.id!==id});"
            "if(state.filterMonth&&!state.records.some(function(x){return mkey(x.paymentDate)===state.filterMonth}))state.filterMonth='';"
            "save();renderList();closeEdit();toast('\u5df2\u5220\u9664\u4e00\u6761\u8bb0\u5f55')}" + chr(10) + "function closeEdit(){")
    if old4 not in s:
        print("\u627e\u4e0d\u5230 closeEdit\uff0c\u653e\u5f03", file=sys.stderr)
        return 1
    s = s.replace(old4, new4, 1)

    with io.open(PATH, "w", encoding="utf-8") as f:
        f.write(s)
    print("\u8865\u4e01\u5b8c\u6210\uff0c\u65b0\u957f\u5ea6", len(s))
    return 0


sys.exit(main())
