import os

def before_apk_assemble(toolchain):
    manifest = os.path.join("src", "main", "AndroidManifest.xml")
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "manifest_extra.xml"), encoding="utf-8") as f:
        receiver = f.read().strip()
    with open(manifest, encoding="utf-8") as f:
        xml = f.read()
    if "org.smartmed.ReminderReceiver" in xml:
        return
    xml = xml.replace("</application>", receiver + "\n</application>", 1)
    with open(manifest, "w", encoding="utf-8") as f:
        f.write(xml)