#!/usr/bin/env bash

ignore_files=$(mktemp)
trap "rm -f $ignore_files" EXIT

cat <<'EOF' >${ignore_files}
gammastep-indicator.desktop
libreoffice-startcenter.desktop
cmake-gui.desktop
electron27.desktop
org.gtk.IconBrowser4.desktop
org.gtk.gtk4.NodeEditor.desktop
org.gtk.PrintEditor4.desktop
org.gtk.WidgetFactory4.desktop
bssh.desktop
bvnc.desktop
qv4l2.desktop
qvidcap.desktop
pcmanfm-qt-desktop-pref.desktop
pcmanfm-desktop-pref.desktop
libfm-pref-apps.desktop
org.xfce.mousepad-settings.desktop
avahi-discover.desktop
org.codeberg.dnkl.footclient.desktop
org.codeberg.dnkl.foot-server.desktop
lstopo.desktop
gtk-lshw.desktop
urxvtc.desktop
urxvt-tabbed.desktop
xterm.desktop
xfce4-about.desktop
panel-preferences.desktop
footclient.desktop
foot-server.desktop
rofi.desktop
rofi-theme-selector.desktop
EOF

printf '%b\n' '<openbox_pipe_menu>
  <item label="Web Browser" name.action="Execute" command.action="firefox" icon="firefox" />
  <item label="Terminal" name.action="Execute" command.action="foot" icon="utilities-terminal" />
  <item label="File Manager" name.action="Execute" command.action="pcmanfm-qt" icon="system-file-manager" />
  <item label="Tweaks" name.action="Execute" command.action="labwc-tweaks" icon="configure" />
  <menu id="pipemeun" label="Places" execute="pipemenu-keybinds.py /home/johan/src/pipemenu-keybinds/rc.xml" />
  <separator />'

labwc-menu-generator -b -I -d -t "foot" -i "${ignore_files}"

printf '%b\n' '<separator />
<menu id="help" label="Help" icon="help">
  <separator label="Online Help" />

  <item label="labwc.github.io" icon="applications-development-web">
    <action name="Execute"><command><![CDATA[firefox https://labwc.github.io]]></command></action>
  </item>

  <separator label="Man Pages" />

  <item label="labwc(1)" icon="deepin-manual">
    <action name="Execute"><command>foot -e man 1 labwc</command></action>
  </item>
  <item label="labwc-config(5)" icon="deepin-manual">
    <action name="Execute" command="foot -e man 5 labwc-config" />
  </item>
  <item label="labwc-theme(5)" icon="deepin-manual">
    <action name="Execute" command="foot -e man 5 labwc-theme" />
  </item>
  <item label="labwc-menu(5)" icon="deepin-manual">
    <action name="Execute" command="foot -e man 5 labwc-menu" />
  </item>
  <item label="labwc-actions(5)" icon="deepin-manual">
    <action name="Execute" command="foot -e man 5 labwc-actions" />
  </item>
  <item label="labnag(1)" icon="deepin-manual">
    <action name="Execute" command="foot -e man 1 labnag" />
  </item>
</menu>

  <menu id="Preferences" label="Preferences" icon="applications-engineering">
    <item label="Edit rc.xml" name.action="Execute" command.action="featherpad ~/.config/labwc/rc.xml" icon="text-x-generic" />
    <item label="Edit autostart" name.action="Execute" command.action="featherpad ~/.config/labwc/autostart" icon="text-x-generic" />
  </menu>

  <menu id="Exit" label="Exit" icon="application-exit">
    <item label="Reconfigure" icon="labwc" >
      <action name="Reconfigure" />
    </item>
    <item label="Exit" icon="application-exit">
      <action name="If">
        <prompt message="Do you really want to exit the compositor?" />
        <then>
          <action name="Exit" />
        </then>
      </action>
    </item>
  </menu>

</openbox_pipe_menu>'
