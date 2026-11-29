- [PREFACE](#PREFACE)
- [PART 1 - THE CRAFT](#PART-1---THE-CRAFT)
  - [1.a - What is a desktop?](#1a---What-is-a-desktop)
  - [1.b - Desktop-crafting as an artform](#1b---Desktop-crafting-as-an-artform)
  - [1.c - The difference between customisation and design](#1c---The-difference-between-customisation-and-design)
  - [1.d - Coherence and restraint](#1d---Coherence-and-restraint)
- [PART 2 - THE FOUNDATION](#PART-2---THE-FOUNDATION)
  - [2.a - Design intentions and requirements](#2a---Design-intentions-and-requirements)
  - [2.b - Technology stack](#2b---Technology-stack)
  - [2.c - Distribution](#2c---Distribution)
  - [2.d - Compositor](#2d---Compositor)
  - [2.e - Desktop capabilities and components](#2e---Desktop-capabilities-and-components)
    - [Display management](#Display-management)
    - [Panel](#Panel)
    - [Backgrounds](#Backgrounds)
    - [Decorations](#Decorations)
    - [Application management](#Application-management)
    - [Menus](#Menus)
    - [Launchers](#Launchers)
    - [Notifications](#Notifications)
- [PART 3 - THE DESKTOP TAKES SHAPE](#PART-3---THE-DESKTOP-TAKES-SHAPE)
  - [3.a - Substrate](#3a---Substrate)
  - [3.b - Base dependencies](#3b---Base-dependencies)
  - [3.c - Desktop One](#3c---Desktop-One)
    - [Palette](#Palette)
    - [Initial steps](#Initial-steps)
    - [Themes and fonts](#Themes-and-fonts)
      - [Qt Theme](#Qt-Theme)
      - [Gtk Theme](#Gtk-Theme)
      - [Compositor Theme](#Compositor-Theme)
    - [Wallpaper](#Wallpaper)
    - [Panel](#Panel)
    - [Window switching](#Window-switching)
    - [Conclusion](#Conclusion)
  - [3.d - Desktop Two](#3d---Desktop-Two)
  - [3.d - Desktop Three](#3d---Desktop-Three)
- [PART 4 - THE ENGINEERING](#PART-4---THE-ENGINEERING)

# PREFACE

As the original author of the Wayland compositor `labwc`, I have occasionally
encountered questions along the lines of: "Is there a guide to setting up the
desktop?"

It is an understandable question. I have experienced it myself: firing up a
mainstream Linux distribution, installing `labwc`, holding my breath, only to
be greeted by a black screen and an austere-looking context menu. Most widely
distributed compositors, by comparison, come with at least some modest desktop
provisions, such as a bar or panel, and perhaps a default wallpaper.

But I think there is a distinction between setting up a compositor and building
a desktop. The latter involves considerably more than configuring the
compositor or adding a few components to an `autostart` file. It is about
selecting, integrating and refining a collection of independent components to
create a coherent working environment.

This book is an attempt to explore that process: desktop construction as both a
design activity and an engineering discipline.

# PART 1 - THE CRAFT

This section discusses the craft of desktop building in a technology agnostic
way.

## 1.a - What is a desktop?

A computer desktop is the interactive environment through which a person
engages with and makes use of a computer. It brings together visual
presentation, interaction mechanisms, applications, tools and services to
provide a coherent and usable working environment.

A desktop is an unusual kind of artefact - something that many people use every
day, often for hours at a time, yet rarely consider as a thing in its own
right. Some might think of desktops in terms of the software that they consist
of, like window managers, panels, menus, launchers and applications. Yet the
desktop is more than the sum of these parts. It is an environment that has been
designed, assembled and shaped to provide a particular experience.

Building a desktop is therefore both a design activity and an engineering
exercise. It involves questions of aesthetics, usability and personal taste,
alongside questions of architecture, integration and technical implementation.

## 1.b - Desktop-crafting as an artform

A desktop is something that is crafted. It is designed and assembled, its
behaviour is shaped, its shortcomings are observed and it is refined over time.

Desktop design is also an art. There are questions of taste, proportion,
rhythm, consistency and character that cannot be resolved through functional
requirements alone.

There is no single correct desktop, but possibly better and worse ways of
realising particular design intentions.

The craft may even be likened to poetry in the sense that it is a dissenting
artform, particularly when seeking beauty in non-mainstream setups.

## 1.c - The difference between customisation and design

Customisation changes how individual components look or behave. Design
considers the experience created by those components collectively.

A desktop can be extensively customised without being particularly well
designed. Changing colours, installing a different panel or replacing a menu
does not necessarily produce a coherent result.

Design begins with intent. What should the desktop feel like? How much
information should it present? How should it direct or avoid directing
attention? Should it be calm, busy, playful, austere or utilitarian? How should
it respond to the user's actions?

A desktop has a visual identity. Its components should look as though they
belong together.

It is therefore useful to establish a visual language relatively early, rather
than treating appearance as something to address after functionality is
complete. This might consider: (i) fonts; (ii) colour palette; (iii) spacing
and alignment rules; (iv) iconography; (v) window decoration; (vi) panel
dimensions and positioning; (vii) surface shapes, borders and shadows; (viii)
interaction states, including hover, focus, active and disabled; and (ix)
animation principles.

These are not independent styling decisions. They form a set of relationships
that should be applied consistently. For example, a panel, menu, notification
and settings window should not independently invent their own spacing, corner
radii, typography and colours.

The objective is not uniformity for its own sake, but a recognisable and
coherent visual language.

## 1.d - Coherence and restraint

The desktop is the experience the user actually encounters. Its quality is
determined not by the merits of individual components, but by how well they
work together.

A desktop does not improve simply because another feature has been added. Every
component creates relationships, dependencies and potential inconsistencies.
Each addition also introduces something that must be maintained, understood and
integrated into the overall experience.

This does not mean that minimalism is an objective. Sometimes there is beauty
in simplicity, and othertimes a more elaborate solution is appropriate. What
matters is that the choices are deliberate and that the resulting desktop has a
recognisable character.

There is also an important distinction between the expression of taste and the
imposition of taste. A desktop can be an expression of personal preference,
while the software components that support it need not impose their authors'
preferences on everyone else.

Coherence is not achieved by making everything identical. It comes from
establishing appropriate relationships between the parts, and ensuring that
they collectively serve the intended experience.

# PART 2 - THE FOUNDATION

This section evaluates design options and begins to down-select technology.

## 2.a - Design intentions and requirements

## 2.b - Technology stack

## 2.c - Distribution

## 2.d - Compositor

The compositor is a central component of a Wayland desktop. It manages the
presentation of surfaces, window positioning, focus and user interaction.

Some compositors are developed as part of comprehensive desktop environments.
GNOME and KDE, for example, provide largely integrated desktop experiences with
their own conventions, applications and supporting infrastructure.

In this book, labwc is used as the foundation.

Labwc is a stacking Wayland compositor inspired by Openbox. It is deliberately
focused on window management and does not attempt to provide a complete desktop
environment. This makes it particularly useful for exploring desktop
construction.

## 2.e - Desktop capabilities and components

### Display management

<!-- Outputs, resolution, scaling -->

### Panel

### Backgrounds

### Decorations

### Application management

<!-- Launching, identification, tracking -->

### Menus

### Launchers

### Notifications

# PART 3 - THE DESKTOP TAKES SHAPE

In this section, several desktops are built to explore the craft in practice.
They are kept simple and avoid implementing all the capabilities and design
considerations identified in parts 1 and 2 of this book.

## 3.a - Substrate

A bare-bones Arch Linux installation with labwc will be used as the starting
point for constructing the desktops in this book. The choice of distribution is
largely irrelevant in the context of building desktops, and was chosen because:
(i) I - the author - am quite familiar with it; (ii) it is a rolling release
distribution containing the latest version of packages which can be quite
helpful for this exercise; and (iii) it provides a relatively straightforward
way to establish a minimal system and install only the components needed.

This book does not intend to give an in-depth guide on setting up Arch Linux,
but here are some quick pointers:

1. Download the Arch Linux .iso (`archlinux-x86_64.iso`).
2. Boot the installation image and run `archinstall`.
3. Under `profile`, select `labwc`
4. Select a partition and create a user
5. Reboot

Qemu can be used if no spare computer is available. Simply take these steps:

```
qemu-img create -f qcow2 archlinux-x86_64.iso.qcow2 16G
qemu-system-x86_64 -enable-kvm -m 2048 -nic user,model=virtio 
	-drive file=archlinux-x86_64.iso.qcow2,media=disk,if=virtio \
	-display gtk -cpu host -vga qxl -cdrom archlinux-x86_64.iso
```

On subsequent runs, use the same `qemu-system-x86_64` command but leave out
the `-cdrom` option.

This Arch Linux base installation with the "labwc profile" is very minimal and
has few explicitly installed packages. For anyone coming from distributions
with big Desktop Environments installed by default, it may not be intuitive
just how bare-bones the setup is at this point. To explore this further,
consider the following points:

1. Running `free -h` shows that a mere 408 MiB of harddisk space is used.
2. `df -h` shows that 2.9 GiB is used on `/`
3. `pacman -S plasma-meta` gives the output below. Doing the same for gnome
   generates a similar result.

```
Total Download Size:  688.97 MiB
Total Installed Size: 2500.57 MiB
```

The substrate contains enough to start the compositor and launch programs, but
not much more in the way of a desktop.

If your preferred Operating System (OS) is a different one, a position similar
to that described above should be easily obtained by installing `labwc`.
Depending on the OS, start the compositor by either choosing it in the Display
Manager (graphical login program) or running the command `labwc` from the
command-line screen (TTY).

![img/3-a-001.png](img/3-a-001.png)\
*Figure 3-a-001: The `archinstall` setup program in which a dedicated `labwc`
profile can be chosen.*

![](img/3-a-002.png)\
*Figure 3-a-002: Display Manager SDDM for logging in and starting `labwc`.*

![](img/3-a-003.png)\
*Figure 3-a-003: When starting `labwc` with not prior configuration, there is
not a lot that first meets the eye.*

## 3.b - Base dependencies

A few more base package are needed to create a very simple desktop. The
instructions in "Desktop One" assume that the ones listed below have been
installed.

[bin/install-arch-linux-packages.sh](bin/install-arch-linux-packages.sh)

```
  labwc-themes          # themes for graphics like titlebar and window-swticher
  labwc-tweaks          # compositor configuration GUI tool
  labwc-menu-generator  # helper for labwc root-menu

  swaybg                # wallpaper setter
  swaylock              # screen locker
  swayidle              # idle manager for screensaver and power management
  foot                  # terminal
  wtype                 # keyboard input simulator (like xdotool)
  wlr-randr             # manage outputs (monitors)
  grim                  # screen shooter
  slurp                 # tool to select screen region
  wf-recorder           # screen recorder
  wl-clipboard          # clipboard tools like wl-copy

  wmenu                 # simple application launcher
  rofi                  # advanced application launcher
  xfce4-panel           # Xfce panel

  kvantum               # set Qt theme
  qt6ct                 # set Qt theme

  ttf-dejavu            # font
  papirus-icon-theme    # icon theme
  gnome-themes-extra    # needed to enable Adwaita-dark

  git
  man
  gcc
  pkg-config
  gnome-keyring
  bash-completion
  mc
  pandoc

  lximage-qt            # LXQt image viewer
  featherpad            # LXQt text editor
  pcmanfm-qt            # LXQt file manager

  gnome-text-editor     # Gtk4 test client
  mousepad              # Gtk3 test client
  thunar                # Gtk3 test client
```

The starting point for construction has been reached - a blank canvas.

## 3.c - Desktop One

To start with a simple but usable desktop will be created. It will note have
all the conveniences that may eventually be wanted, nor will it be particularly
sophisticated. The intention is to establish a foundation: something that can
launch applications, provide a consistent appearance and be used for ordinary
work.

This initial desktop will be built with static configuration files without any
supporting scripts. Also, settings will be hard-coded with no attempt to set
desktop-wide variables in one place. This is a conscious approach to keep the
setup as simple as possible to help the reader understand the construct.

### Palette

The palette is deliberately restrained, using a small number of closely related
dark greys, with white and mid-grey for contrast. It draws inspiration from
Adwaita-Dark and KvGnomeDark, which will be examined later. The same palette is
reflected in the labTeallach compositor theme.

<img src="assets/swatch-282828.png" alt="#282828" /> <img src="assets/swatch-2e2e2e.png" alt="#2e2e2e" /> <img src="assets/swatch-303030.png" alt="#303030" /> <img src="assets/swatch-353535.png" alt="#353535" /> <img src="assets/swatch-505050.png" alt="#505050" /> <img src="assets/swatch-909090.png" alt="#909090" /> <img src="assets/swatch-ffffff.png" alt="#ffffff" />

| color     | purpose                |
| --------- | ---------------------- |
| `#282828` | Main background        |
| `#2e2e2e` | Secondary background   |
| `#303030` | Surface                |
| `#353535` | Raised surface         |
| `#505050` | Borders and separators |
| `#909090` | Secondary text         |
| `#ffffff` | Primary text           |

### Initial steps

Before doing anything else, a way to launch applications is needed. A root menu
is a convenient starting point: it provides access to installed applications
without requiring a panel, dock or other desktop component.

To avoid manually populating the root menu, the command `labwc-menu-generator`
is used to search the system for installed programs.

Create `~/.config/labwc/menu.xml`:

```XML
<openbox_menu>
<menu id="root-menu">
  <menu id="Applications" label="Applications" execute="labwc-menu-generator -p -n" />
  <separator />
  <item label="Reconfigure">
    <action name="Reconfigure" />
  </item>
  <item label="Exit">
    <action name="If">
      <prompt message="Do you really want to exit the compositor?" />
      <then>
        <action name="Exit" />
      </then>
    </action>
  </item>
</menu>
</openbox_menu>
```

Then run the command `labwc -r` to load the menu, and launch `labwc-tweaks` and
set the keyboard layout. The command `labwc -r` reloads the configuration
without re-starting the compositor.

The menu is accessed using the configured root-menu binding which is
right-clicking the desktop by default.

<img src="img/3-c-001.png" />
<img src="img/3-c-003.png" />

### Themes and fonts

> WARNING: On systems containing already configured Desktop Environments, the
> steps below may cause wider changes.

Linux applications are built using different graphical toolkits. GTK and Qt are
two of the most prominent, and each has its own approach to configuring themes,
fonts and icons. This presents a particular challenge when building a desktop
environment from independent components. Without some coordination,
applications can look quite different from one another, even when they are
running on the same desktop. This will be addressed this by choosing a common
visual direction and configuring both toolkits accordingly.

On a system, such as this, with no configured toolkit or icon theme, clients
using Gtk and Qt look raw and different. The screenshots below show:

- `featherpad` (Qt6)
- `mousepad` (Gtk3)
- `gnome-text-editor` (Gkt4)
- `pcmanfm-qt` (Qt6)
- `thunar` (Gtk3)

<img src="img/3-c-004.png" />
<img src="img/3-c-005.png" />

#### Qt Theme

Qt applications use a platform theme integration to determine how they obtain
desktop-wide settings. For this purpose, `qt6ct` will be used in combination
with `kvantum` as the widget style.

Set the Qt theme by taking the following steps:

1. Set `QT_QPA_PLATFORMTHEME=qt6ct` in `~/.config/labwc/environment`.
   `QT_QPA_PLATFORMTHEME` is an environment variable and the labwc environment
   file is a way of making it available to applications launched in the
   compositor.
2. Run `labwc -r` to make the environment variable available to applications.
3. Open `qt6ct` (called "Qt6 Settings" in the root-menu), and choose style
   `kvantum` under the "Appearance" tab.
4. Whilst in `qt6ct`, select `Papirus-Dark` under the "Icon Theme" tab.
5. Also set `DejaVu Sans 10` under the "Font" tab.
6. Open `kvantummanager` and select the `KvGnomeDark` theme.

<img src="img/3-c-010.png" />
<img src="img/3-c-011.png" />
<img src="img/3-c-012.png" />

#### Gtk Theme

Setting the Gtk theme and font is simpler. The appearance of GTK applications
can be set using the command `gsettings` without needing a separate GUI
settings application.

Issue these commands:

[desktop-one/bootstrap.sh](desktop-one/bootstrap.sh)

```
gsettings set org.gnome.desktop.interface gtk-theme 'Adwaita-dark'
gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
gsettings set org.gnome.desktop.interface icon-theme 'Papirus-Dark'

gsettings set org.gnome.desktop.interface font-name 'DejaVu Sans 10'
gsettings set org.gnome.desktop.interface document-font-name 'DejaVu Serif 10'
gsettings set org.gnome.desktop.interface monospace-font-name 'DejaVu Sans Mono 10'

gsettings set org.gnome.desktop.wm.preferences titlebar-font 'DejaVu Sans 10'
```

#### Compositor Theme

Finally, the compositor (labwc) is configured to use the same visual direction.
This brings the window decorations into line with the applications and gives
the desktop a more coherent appearance.

This can be achieved by manually editing the file `~/.config/labwc/rc.xml` or
smiply use `labwc-tweaks` to set:

- Theme `labTeallach`
- Icon theme `Papirus-Dark`

<img src="img/3-c-014.png" />

### Wallpaper

Setting the background wallpaper calls for a GUI application to select images,
but that requires executables to be written so in this first simple desktop a
simple `swaybg` command will be used to set a color only. This will be achieved
in two steps, namely: (1) issue the command in the launcher `wmenu`; and (2)
make the background color persisntent by adding the command to the `autostart`
file.

The swaybg command could of course be issued in a terminal, but it is not an
ideal approach because it then blocks any further commands, and swaybg would be
killed if the terminal is closed. There are ways of dealining with those
issues, but a neater approach is to use the launcher `wmenu`. To accomplish
this, take the following steps:

1. Bind the super key in `rc.xml` as shown below.
2. Reconfigure the compositor (either by selecting Reconfigure in the root menu
   or by issuing the command `labwc -r` in a terminal.
3. Press the left super key to open `wmenu` (at the top of the screen)
4. Type in the command `swaybg -c '#222222'` (or whatever color you prefer) and
   press enter.
5. Make the setting persistent by adding the same command to `autostart`.

[desktop-one/rc.xml](desktop-one/rc.xml)

```
  <keyboard>
    <default />
    <keybind key="Super_L" onRelease="yes">
      <action name="Execute" command="wmenu-run" />
    </keybind>
  </keyboard>
```

[desktop-one/autostart](desktop-one/autostart)

```
swaybg -c '#141414' &
```

<img src="img/3-c-020.png" />

### Panel

At this point, a basic desktop has been established. Applications can be
launched from the root menu, and GTK and Qt applications share a broadly
consistent appearance. However, it is still quite primitive in that there is no
persistent indication of which applications are running. The installation of a
panel is a simple solution to this short-coming. For this desktop,
`xfce4-panel` will be used as it is widely packagedi, easy to setup and follows
the system wide Gtk theme and therefore blends in well without furthing
tweaking.

Start the `xfce4-panel` using `wmenu` (which can be started by pressing the
left super key if the steps in the wallpaper section have been followed). Also
add `xfce4-panel` to `autostart` as shown below to automatically start the
panel every time a session is started.

[desktop-one/autostart](desktop-one/autostart)

```
xfce4-panel &
```

This is not intended to be a tutorial on configuring the `xfce4-panel`, but the
screenshots give some pointers which may be helpful.

<img src="img/3-c-030.png" />
<img src="img/3-c-031.png" />
<img src="img/3-c-032.png" />

### Window switching

<img src="img/3-c-040.png" />

### Conclusion

<img src="img/3-c-041.png" />

```
swaybg -c '#141414' &
xfce4-panel &
```

## 3.d - Desktop Two

This work on this desktop has not started yet, but early thoughts indicate:

- Introduce some scripts to glue components together
- Palette based on https://github.com/NLKNguyen/papercolor-theme
- Foot theme /usr/share/foot/themes/paper-color-light
- Compositor theme: labGutterSnipe
- Kvantum theme: KvGutterSnipe
- Gtk theme: Adwaita
- Icon theme: Zafiro
- Develop menu to provide something approaching that of BunsenLabs
- t2play panel


<img src="assets/swatch-eeeeee.png" /> <img src="assets/swatch-444444.png" /> <img src="assets/swatch-eeeeee.png" /> <img src="assets/swatch-af0000.png" /> <img src="assets/swatch-008700.png" /> <img src="assets/swatch-5f8700.png" /> <img src="assets/swatch-0087af.png" /> <img src="assets/swatch-878787.png" /> <img src="assets/swatch-005f87.png" /> <img src="assets/swatch-764e37.png" /> <img src="assets/swatch-bcbcbc.png" /> <img src="assets/swatch-d70000.png" /> <img src="assets/swatch-d70087.png" /> <img src="assets/swatch-8700af.png" /> <img src="assets/swatch-d75f00.png" /> <img src="assets/swatch-d75f00.png" /> <img src="assets/swatch-4c7a5d.png" /> <img src="assets/swatch-005faf.png" />

## 3.d - Desktop Three

This work on this desktop has not started yet, but early thoughts indicate:

- Palette based on Catppuccin-mocha-blue
- Kvantum theme: https://github.com/catppuccin/kvantum (catppuccin-mocha-blue)
- Gtk theme: AUR catppuccin-gtk-theme-mocha (catppuccin-mocha-blue-standard+default)
- Crystal dock
- Rofi applets

# PART 4 - THE ENGINEERING

In this section, functionality and capability are explored at a deeper level.

