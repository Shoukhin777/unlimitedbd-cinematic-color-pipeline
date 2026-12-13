# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def current_project(app):
    pm=app.GetProjectManager()
    p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no project")
    return p
def run(d):
    fmt=d["source_format"];src=d["source_space"];ap=d["display_transform_applied"];work=d["working_space"];out=d["output_space"];ts=rows(d["transforms"],6)
    if fmt not in ("exr","png","mp4") or src not in ("scene-linear-rec709","acescg","rec709-gamma24","srgb") or type(ap) is not bool or work not in ("davinci-wide-gamut-intermediate","acescct","rec709-gamma24") or out!="rec709-gamma24":raise ValueError("unsupported declared space")
    if any(x not in ("input-to-working","working-to-output","display-transform") for x in ts):raise ValueError("unsupported transform")
    issues=[]
    if fmt=="exr" and ap:issues.append("display_baked_into_exr")
    if fmt=="exr" and src not in ("scene-linear-rec709","acescg"):issues.append("exr_not_declared_linear")
    if fmt in ("png","mp4") and src in ("scene-linear-rec709","acescg"):issues.append("display_media_declared_linear")
    if ap and "display-transform" in ts:issues.append("double_display_transform")
    if len(set(ts))!=len(ts):issues.append("duplicate_transform")
    expected=["input-to-working","working-to-output"]
    if ts!=expected:issues.append("unexpected_transform_order")
    return {"compatible":not issues,"issues":issues,"source_space":src,"working_space":work,"output_space":out,"metadata_verified":False}
def inspect(app):
    p=current_project(app);keys=("colorScienceMode","colorSpaceInput","colorSpaceTimeline","colorSpaceOutput","timelineFrameRate")
    values={}
    for k in keys:
        v=p.GetSetting(k);values[k]=v if isinstance(v,str) and v and len(v)<=200 else None
    return {"observed_settings":values,"metadata_verified":False}
