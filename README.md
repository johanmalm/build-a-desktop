- [PREFACE](#PREFACE)
- [PART 1 - THE CRAFT](#PART-1---THE-CRAFT)
  - [1.a - What is a desktop?](#1a---What-is-a-desktop)
  - [1.b - Desktop-crafting as an artform](#1b---Desktop-crafting-as-an-artform)
  - [1.c - The difference between customisation and design](#1c---The-difference-between-customisation-and-design)
  - [1.d - Coherence and restraint](#1d---Coherence-and-restraint)
- [PART 2 - THE FOUNDATION](#PART-2---THE-FOUNDATION)
  - [2.a - Design intentions and requirements](#2a---Design-intentions-and-requirements)
    - [Openbox and tint2 tradition](#Openbox-and-tint2-tradition)
    - [Simplicity](#Simplicity)
    - [Pedagogy](#Pedagogy)
  - [2.b - Technology stack](#2b---Technology-stack)
    - [Operating System](#Operating-System)
    - [Display System](#Display-System)
    - [Pedigree](#Pedigree)
    - [Toolkits](#Toolkits)
  - [2.c - Compositor](#2c---Compositor)
    - [Analysis](#Analysis)
    - [Conclusion](#Conclusion)
  - [2.d - Theming](#2d---Theming)
    - [Qt](#Qt)
  - [2.e - Desktop components](#2e---Desktop-components)
    - [Introduction](#Introduction)
    - [Configuration](#Configuration)
    - [Panel](#Panel)
    - [Backgrounds](#Backgrounds)
    - [Launchers](#Launchers)
  - [2.f - Applications](#2f---Applications)
    - [Context](#Context)
    - [Choice](#Choice)
- [PART 3 - THE DESKTOP TAKES SHAPE](#PART-3---THE-DESKTOP-TAKES-SHAPE)
  - [3.a - Substrate](#3a---Substrate)
  - [3.b - Base dependencies](#3b---Base-dependencies)
  - [3.c - Desktop One](#3c---Desktop-One)
    - [Palette](#Palette)
    - [Menu](#Menu)
    - [Themes and fonts](#Themes-and-fonts)
      - [Qt Theme](#Qt-Theme)
      - [Gtk Theme](#Gtk-Theme)
      - [Compositor Theme](#Compositor-Theme)
    - [Wallpaper](#Wallpaper)
    - [Panel](#Panel)
    - [Window switching](#Window-switching)
    - [Conclusion](#Conclusion)
  - [3.d - Desktop Two](#3d---Desktop-Two)
    - [Palette](#Palette)
    - [Menu](#Menu)
    - [Themes](#Themes)
    - [Panel](#Panel)
    - [Window switching](#Window-switching)
    - [Conclusion](#Conclusion)
  - [3.d - Desktop Three](#3d---Desktop-Three)
- [EPILOGUE](#EPILOGUE)
  - [4.1 Theming](#41-Theming)
    - [Qt](#Qt)
    - [Universal Packaging](#Universal-Packaging)

# PREFACE

As the original author of the Wayland compositor labwc, I have occasionally
encountered questions along the lines of: "Is there a guide to setting up the
desktop?"

It is an understandable question. I have experienced it myself: firing up a
mainstream Linux distribution, installing labwc, holding my breath, only to be
greeted by a black screen and an austere-looking context menu. Most widely
distributed compositors, by comparison, come with at least some modest desktop
provisions, such as a bar or panel, and perhaps a default wallpaper.

But I think there is a distinction between setting up a compositor and building
a desktop. The latter involves considerably more than configuring the
compositor or adding a few components to an autostart file. It is about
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
provide a coherent and usable working medium.

A desktop is an unusual kind of artefact - something that many people use every
day, often for hours at a time, yet rarely consider as a thing in its own
right. Some might think of desktops in terms of the software that they consist
of, like window managers, panels, menus, launchers and applications. Yet the
desktop is more than the sum of these parts. It is an environment that has been
designed, assembled and shaped to provide a particular experience.

Building a desktop is therefore both a design activity and an engineering
exercise. It involves questions of aesthetics, usability and personal taste,
alongside questions of architecture, integration and technical implementation.

References:

- [https://en.wikipedia.org/wiki/Desktop_metaphor](https://en.wikipedia.org/wiki/Desktop_metaphor)
- [https://en.wikipedia.org/wiki/Desktop_environment](https://en.wikipedia.org/wiki/Desktop_environment)
- [https://en.wikipedia.org/wiki/Wayland_(protocol)](https://en.wikipedia.org/wiki/Wayland_(protocol))
- [https://wiki.archlinux.org/title/Desktop_environment](https://wiki.archlinux.org/title/Desktop_environment)

## 1.b - Desktop-crafting as an artform

A desktop is something that is crafted. It is designed, assembled, and refined
over time. Desktop design is also an art. There are questions of taste,
proportion, rhythm, consistency and character that cannot be resolved through
functional requirements alone.

A number of sub-cultures have grown around this artform, where enthusiasts
share screenshots of their desktops as a means of creative expression,
inspiration and exchange. Communities such as [BunsenLabs], [Omarchy] and the
various desktop-customisation threads on [Reddit] provide spaces where people
showcase their work, discover new ideas and draw inspiration from one another.
Videos also exist as an outlet of the same type of content, for example
[ArchCraft].

[BunsenLabs]: https://forums.bunsenlabs.org/viewforum.php?id=8
[Reddit]: https://www.reddit.com/r/hyprland/
[ArchCraft]: https://www.youtube.com/playlist?list=PLHd3Mu2hX7-s
[Omarchy]: https://omarchy.org/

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
belong together. It is therefore useful to establish a visual language
relatively early, rather than treating appearance as something to address after
functionality is complete. This might consider: (i) fonts; (ii) colour palette;
(iii) spacing and alignment rules; (iv) iconography; (v) window decoration;
(vi) panel dimensions and positioning; (vii) surface shapes, borders and
shadows; (viii) interaction states, including hover, focus, active and
disabled; and (ix) animation principles.

These are not independent styling decisions. They form a set of relationships
that should be applied consistently. For example, a panel, menu, notification
and settings window should not independently invent their own spacing, corner
radii, typography and colours.

The objective is not uniformity for its own sake, but a recognisable and
coherent visual language.

## 1.d - Coherence and restraint

As explored in previous sections, the desktop can be thought of as the
experience the user actually encounters. Its quality is not solely determined
by the merits of individual components, but by how well they work together.

Furthermore, a desktop does not improve simply because another feature has been
added. Every component creates relationships, dependencies and potential
inconsistencies. Each addition also introduces something that must be
maintained, understood and integrated into the overall experience.

This does not mean that minimalism is an objective. Sometimes there is beauty
in simplicity, and othertimes a more elaborate solution is appropriate. What
matters is that the choices are deliberate and that the resulting desktop has a
recognisable character.

To conclude, coherence is not achieved by making everything identical. It comes
from establishing appropriate relationships between the parts, and ensuring
that they collectively serve the intended experience.

# PART 2 - THE FOUNDATION

This section evaluates design options and begins to down-select technology.

Data from the Arch Linux pkgstats service has been used in analyses in this
section. It is a useful source of comparative data, but please note that its
figures represent reported package installations amongst participating Arch
Linux users, rather than actual usage or market share. They should therefore be
treated as indicative rather than definitive.

## 2.a - Design intentions and requirements

The objective is to create desktops that are modest in their construction but
considered in their design.

### Openbox and tint2 tradition

The starting point for this book is a particular appreciation of the Linux
desktop tradition represented by combinations such as [Openbox] and [tint2].
There is something appealing about these setups: their simplicity, restraint
and character. They demonstrate that a pleasing and capable desktop need not be
part of a large, integrated desktop environment. The intention is to explore
that tradition, while making use of the possibilities offered by contemporary
Wayland software.

[Openbox]: https://openbox.org/
[tint2]: https://gitlab.com/o9000/tint2

### Simplicity

The desktops developed in this book will therefore favour: (i) a relatively
small collection of parts; (ii) a consistent visual language spanning
applications and desktop components; and (iii) the avoidance of unnecessary
visual clutter and complexity. These principles are not intended to impose a
particular appearance or prescribe a universal desktop design. They establish a
starting point from which individual design decisions can be made.

### Pedagogy

Regarding maintainability, some compromises will be made in favour of clarity
and simplicity. Configuration will often be specified directly rather than
abstracted into shared settings or variables, making individual examples easier
to follow.  Similarly, components will generally be configured to work
independently, avoiding unnecessary dependencies on other components. A more
mature desktop might benefit from additional abstraction and integration, but
introducing these too early would obscure the underlying construction and make
the examples harder to understand.

## 2.b - Technology stack

### Operating System

For the practical examples in this book, Arch Linux will be used as the
underlying distribution.

There are several reasons for this choice. Arch provides a relatively minimal
starting point, allowing the desktop to be assembled without first having to
remove or work around the assumptions of a preconfigured desktop. Its
rolling-release model also makes recent versions of Wayland software readily
available, which is useful when working with a rapidly evolving ecosystem.

The package manager and the Arch User Repository provide access to a broad
range of software. This is particularly helpful when assembling a desktop from
components that may not all be available in the official repositories.

Arch is not a requirement, however. The principles and much of the
configuration presented here should apply to other distributions that provide
suitable Wayland support and access to the required software. The choice of
distribution is primarily a practical decision: it provides the substrate on
which the desktop will be built.

The intention is to keep that substrate as small as reasonably possible, adding
only what is needed as the desktop takes shape.

### Display System

The desktop will be built around the Wayland display system, using
independently developed applications and components wherever practical.

See [freedesktop.org] for information on many of the projects which underpin
the Wayland eco-system and therefore the desktop that will be built in this
book.  Examples include Cairo, Mesa, Pixman, libinput, wlroots and Wayland
itself.

It is also worth noting at this point that [freedesktop.org] promote many
specifications and standards to help Desktop Enironmentss co-exist, for example
the Base Directory Specification, Desktop Entry specification and
`xdg-desktop-portal`.

Much of this will not be specifically called out in this book as it is
typically integrated at a lower level, but there are times when the role of
system integrator of desktop components comes into direct contact with XDG
related choices. The setting of environment variable `XDG_CURRENT_DESKTOP`
enables for example: (i) `xdg-desktop-portal` to function; (ii) tools like
`xdg-open` to operate correctly; (iii) and the correct name-space for
mimeapps.list so that clients like `pcmanfm-qt` can associate the right apps
with files.

When building desktops in Part 3, `XDG_CURRENT_DESKTOP=labwc;wlroots` will be
used. More on that later.

[freedesktop.org]: https://www.freedesktop.org/

### Pedigree

The emphasis will be on using established, readily available software rather
than reinventing things unnecessarily. This is not an absolute rule, and some
less conventional components will be used where they offer particular
advantages.

Preference will be given to software that supports standard Wayland protocols
and existing desktop conventions. This reduces the need for bespoke integration
and makes it possible to draw upon a broad range of independently developed
components.

There will also be a general preference for contemporary graphical toolkits.
Qt6 and GTK4 will therefore be preferred over earlier versions where there is a
reasonable choice. This reflects a desire to build on technologies that are
actively developed and likely to remain relevant, rather than introduce
dependencies that are increasingly in maintenance mode.

There are practical trade-offs, however. GTK3, for example, can be easier to
theme than GTK4, and some established applications and desktop components
continue to use it. Indeed, Desktop One in Part 3 uses `xfce4-panel`, which is
based on GTK3. The objective is not to impose an arbitrary version requirement,
but to favour contemporary technologies without disregarding useful and
well-established software.

### Toolkits

Rather than adopting a single graphical toolkit or framework, the approach is
to make use of the existing Linux desktop ecosystem. This means combining
software developed using different technologies, provided that the components
can work together and contribute to a coherent desktop.

GTK and Qt are particularly important in this respect. Both have
well-established application ecosystems and are widely used across Linux
distributions. There is no particular reason to favour one over the other, and
a desktop should be able to accommodate applications from both without
compromising its overall appearance.

The same principle applies to other desktop components. Panels, menus,
launchers, notification services and background utilities need not share an
implementation language or graphical toolkit. Their suitability is determined
more by their functionality, integration capabilities, resource requirements
and visual characteristics than by the technology used to develop them.

## 2.c - Compositor

### Analysis

The compositor is a central component of a Wayland desktop. It manages the
presentation of surfaces, window positioning, focus and user interaction.

During the early 2010s, Openbox and Xfwm4 were among the more prominent
stacking window managers in the X.Org ecosystem.

![img/2-b-001.png](img/2-b-001.png)\
*Figure 2-b-001: Comparison of window managers.*

![img/2-b-002.png](img/2-b-002.png)\
*Figure 2-b-002: Comparison of openbox and xfwm4 with mutter and kwin.*

Mutter and KWin are not considered here. Although both are capable compositors,
they are closely associated with GNOME and KDE Plasma respectively, and their
integration with those desktops makes them less natural foundations for the
type of independently assembled desktop explored in this book.

Considering the list of [Arch Linux Stacking Compositors] available in the
official repositories, the principal candidates for a stacking compositor setup
are labwc, Wayfire and cosmic-comp.

[Arch Linux Stacking Compositors]: https://wiki.archlinux.org/title/Wayland#Compositors

```sh
$ pkgstats show labwc wayfire cosmic-comp
cosmic-comp    2.96
labwc          2.71
wayfire        0.61
```
*Note: Data from December 2026.*

![img/2-b-003.png](img/2-b-003.png)\
*Figure 2-b-003: Comparison of labwc, wayfire and cosmic-comp.*

The [Arch Linux pkgsstats Window Manager comparison] provides a broader
perspective. It indicates that labwc has achieved a reasonable level of
adoption amongst Wayland and X.Org window managers.

[Arch Linux pkgsstats Window Manager comparison]: https://pkgstats.archlinux.de/fun/Window%20Managers/current

```sh
$ pkgstats show hyprland sway i3-wm weston niri openbox cage xorg-twm labwc awesome fluxbox bspwm qtile icewm xmonad
hyprland       20.81
sway           11.83
i3-wm          9.59
weston         8.61
niri           8.19
openbox        6.61
cage           6.43
xorg-twm       4.71
labwc          2.71
awesome        2.62
fluxbox        1.46
bspwm          1.32
qtile          0.96
icewm          0.91
xmonad         0.85
```
*Note: Data from December 2026.*

Readers preferring tiling or dynamic window management have several
well-established alternatives. The following figures provide an indication of
their relative adoption within the Arch Linux community.

```sh
$ pkgstats show hyprland sway niri umbriel qtile mangowm river-classic
hyprland       20.81
sway           11.83
niri           8.19
qtile          0.96
mangowm        0.58
river-classic  0.50
umbriel        0.14
```
*Note: Data from December 2026.*

![img/2-b-005.png](img/2-b-005.png)\
*Figure 2-b-005: Comparison of hyprland, sway, niri, umbriel, qtile, mangowm, river-classic*

References:

- [https://pkgstats.archlinux.de/compare/packages/labwc,cosmic-comp,wayfire](https://pkgstats.archlinux.de/compare/packages/labwc,cosmic-comp,wayfire)
- [https://pkgstats.archlinux.de/compare/packages/hyprland,sway,niri,umbriel,qtile,mangowm,river-classic](https://pkgstats.archlinux.de/compare/packages/hyprland,sway,niri,umbriel,qtile,mangowm,river-classic)
- [https://pkgstats.archlinux.de/compare/packages/i3-wm,bspwm,awesome,xmonad](https://pkgstats.archlinux.de/compare/packages/i3-wm,bspwm,awesome,xmonad)

### Conclusion

Against the intentions set out in section 2.a, labwc will be used as the
compositor for the desktops built in part 3 given that it is the spiritual
descendent of [Openbox].

Its stacking window-management model will be familiar to users of traditional
desktops, with overlapping windows that can be moved, resized and arranged
freely.

Much of this book concerns the selection, construction and integration of
desktop components rather than the compositor itself. Consequently, although
labwc provides the foundation for the examples, many of the ideas and
techniques explored here are applicable to other compositors too.

## 2.d - Theming

### Qt

The appearance of a Qt application depends on the Qt version, the UI technology
it uses, and the platform integration and style plugins available on the
system.

Qt does not provide a single desktop-wide configuration mechanism for all
aspects of application appearance. Instead, platform theme integration is used
to obtain desktop settings such as fonts, icons and other platform-specific
preferences.

The environment variable `QT_QPA_PLATFORMTHEME` can be used to select the
platform theme plugin. Two relevant options are:

1. `kde`: Uses KDE Plasma's native integration (`plasma-integration`), allowing
   Qt applications to obtain settings from Plasma desktop.
2. `qt6ct`: Uses an independent configuration utility that stores appearance
   settings in `~/.config/qt6ct/qt6ct.conf`, without requiring a big
   eco-systems.
3. `gtk3`: Typically part of qt6-base package. Provides basic Gtk3 file
   dialogs, icons theme and color matching. Visually it falls back to Qt's
   generic Fusion widget style. Note: If using Qt5, gtk3 can be set as the
   qt5ct style, but the intent of this book is to forward fix so it is only
   mentioned here for completeness.

In this book, qt6ct will be used. It is particularly useful in standalone
window-manager and compositor environments.

In qt6ct a style has to be chosen. There are some builtin ones, but for this
book there are against two credible options: kvantum and KDE's breeze. The
latter pulls in lot of KDE dependencies, so kvantum will be chosen for the
desktops in section 3.

## 2.e - Desktop components

### Introduction

Having established the underlying technology stack, compositor and theming
approach, it is now necessary to consider the components that turn a
functioning compositor into a usable desktop.

Unlike a conventional desktop, where many of these facilities are provided as
part of an integrated suite, the approach here is to select them independently.
This offers considerable freedom, but also places responsibility for
integration and consistency on the person building the desktop.

Desktop components are clearly different from typically user-applications.
Common GUI toolkits like Qt and Gtk are not optimised for this use-case which
can result in issues like popup positioning and transparency not working as
expected. Also, when using toolkits like Gtk and Qt for desktop components,
theming and aesthetic finesse quickly becomes limiting (or very complex)
compared with the full control seen in custom-made clients.

Nonetheless, most widely available desktop components are made with Gtk/Qt and
will be used in the simple setups in this book, leaving alternatives for more
advanced ones.

The components considered below are not intended to constitute an exhaustive
list. They represent the facilities that are most relevant to the desktops
developed in Part 3.

### Configuration

Configuration is an important part of desktop construction. It determines not
only how individual components behave, but also how the desktop can be
maintained, reproduced and evolved.

Where practical, preference will be given to components that support plain-text
configuration files. These have several advantages, (i) they can be
version-controlled using tools such as Git; (ii) they are straightforward to
back up and reproduce on another machine; and (iii) they make it easier to
understand precisely how a desktop has been assembled.

Graphical configuration utilities are not necessarily undesirable. Indeed, they
can be useful for discovering available options and making changes
interactively. However, the resulting configuration should ideally remain
accessible and understandable outside the GUI.

Configuration should also be kept relatively close to the component it
controls. Although it is possible to introduce a common configuration layer,
environment variables and supporting scripts to coordinate settings, this adds
another level of abstraction. For the purposes of this book, direct
configuration will generally be preferred. It is worth nothing that there is a
trade-off with this decision, namely that simple changes in look and feel need
to repeated in many place. For example, to change the font, border thickness or
colour across the desktop, many files need to be edited. For the purpose of
simplicy, this is considered a price worth paying.

### Panel

The panel needs to contain a taskbar of running applications. Weirdly, many
modern bars do not provide this functionality, possitly due to influence by
tiling paradigms.

The purpose of a panel should be considered in the context of the intended
desktop experience. A simple task list and clock may be sufficient, whereas a
more elaborate desktop might benefit from additional indicators and controls.

There are several approaches to implementing a panel. Established clients such
as xfce4-panel provide a relatively complete solution, with configurable
items and plugin support. Other projects, such as `ironbar`, offer a more
contemporary approach, with greater emphasis on declarative configuration and
customisation.

[xfce4-panel]: https://docs.xfce.org/xfce/xfce4-panel/start
[ironbar]: https://github.com/jakestanger/ironbar

It is also possible to construct a panel using a general-purpose graphical
toolkit or a more specialised framework such as Quickshell.

There is a trade-off between convenience and control here. An established panel
can provide a considerable amount of functionality without requiring much
implementation effort. A custom panel, on the other hand, offers greater
freedom to establish its appearance and behaviour, but introduces additional
development and maintenance responsibilities.

For this book, the preference is to start with an established component and
only consider something more bespoke where there is a compelling design reason.

The author favours a panel without Gtk/Qt - possibly using cairo and pango
technology. The appears to not be many of those around. Options may include:

- [minibar](https://codeberg.org/mbitsnbites/minibar)

### Backgrounds

The desktop background is an important part of the overall visual composition.
It is often the largest uninterrupted visual surface in the desktop and
therefore has a disproportionate influence on character.

A background need not necessarily be an image. A solid colour, gradient or
relatively restrained pattern can be just as effective.

There are two considerations here: the choice of background and the mechanism
used to display it.

Under Wayland, background management is generally provided by a separate client
using the background layer of the layer-shell protocol. This allows the
background to be managed independently of the compositor.

For the examples in this book, [swaybg] will be used with a few simple wrapper
scripts. As with other components, the objective is not to select the most
feature-rich solution, but one that provides the required functionality without
introducing unnecessary complexity.

[swaybg]: https://github.com/swaywm/swaybg

### Launchers

There are two broadly different approaches with launchers.

The first is a command-oriented launcher, where the user types a command or
selects one from a list. [wmenu] is an example of a relatively simple
implementation, providing a keyboard-driven interface with minimal overhead.

[wmenu]: https://codeberg.org/adnano/wmenu

The second is an application-oriented launcher, which presents installed
applications, often with support for searching, icons, categories and
additional actions. [rofi] is a well-known example and a good choice since
release 2.0.0 where native wayland support was merged (2025).

[rofi]: https://davatorium.github.io/rofi/

## 2.f - Applications

### Context

Historically, desktops typically provided their own window manager and suite of
programs including for example an editor, a terminal and a file manager. For
many prominent ones this is still true today. KDE and GNOME even provide their
own browsers, Konqueror and Epiphany respectively.

It seems like the landscape is changing in that:

1. Increasingly people use their browsers for proportionately more things.
2. Many popular applications are no longer tied to particular desktops.
   Consider for instance Firefox, VS Code, Alacritty and Foot.

### Choice

Small Qt applications will be preferred in this book for two reasons: (i) the
author prefers programming in Qt over Gtk; (ii) big Qt applications are more
likely depend on big chunks of KDE which in itself is not a problem, but in
this book modularity and simplicity are favoured.

This is not a hard rule, where a particular application just makes sense, like
Firefox or Chromium for a browser, then those will clearly be used.

Anyway, the selection of these applications is not a big deal for this book, so
will not be analysed or justified any further. See choice below:

| Type         | Application                   |
|:-------------|:------------------------------|
| File Manager | pcmanfm-qt                    |
| Text Editor  | featherpad                    |
| Image Viewer | lximage-qt                    |
| Web Browser  | firefox                       |
| Terminal     | foot                          |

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

[scripts/install-substrate.sh](scripts/install-substrate.sh)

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
  hyprpicker            # colour picker

  wmenu                 # simple application launcher
  rofi                  # advanced application launcher
  xfce4-panel           # Xfce panel

  kvantum               # set Qt theme
  qt6ct                 # set Qt theme

  ttf-dejavu            # font
  papirus-icon-theme    # icon theme
  gnome-themes-extra    # needed to enable Adwaita-dark

  lximage-qt            # LXQt image viewer
  featherpad            # LXQt text editor
  pcmanfm-qt            # LXQt file manager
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

![](assets/swatch-282828.png) ![](assets/swatch-2e2e2e.png) ![](assets/swatch-303030.png) ![](assets/swatch-353535.png) ![](assets/swatch-505050.png) ![](assets/swatch-909090.png) ![](assets/swatch-ffffff.png)

There is no hard or fast rule on applicability, but the usage is approximately:

- `#282828` Primary background (e.g. active window titlebar)
- `#2e2e2e` Secondary background
- `#303030` Primary surface (e.g.window background)
- `#353535` Secondary surface
- `#505050` Borders and separators
- `#909090` Secondary text
- `#ffffff` Primary text

### Menu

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
  <item label="Reconfigure" name.action="Reconfigure" />
  <item label="Exit" name.action="Exit" />
</menu>
</openbox_menu>
```

Then run the command `labwc -r` to load the menu, and launch `labwc-tweaks` and
set the keyboard layout. The command `labwc -r` reloads the configuration
without re-starting the compositor.

The menu is accessed using the configured root-menu binding which is
right-clicking the desktop by default.

![](img/3-c-001.png)\
*Figure 3-c-001: Compositor root menu including applications installed on the
system. The "Applications" submenu was generated by `labwc-menu-generator`.*

![](img/3-c-003.png)\
*Figure 3-c-003: Setting keyboard layout using the labwc GUI configuration
tool `labwc-tweaks`.*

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

![](img/3-c-004.png)\
*Figure 3-c-004: Application toolkits in their raw default state before Gtk/Qt
widget and icons themes have been set. Top-left: `mousepad` (Gtk3); top-right:
`featherpad` (Qt6); bottom-left: `gnome-text-editor` (Gtk4).*

![](img/3-c-005.png)\
*Figure 3-c-005: Application before Gtk/Qt widget and icons themes have been
set. Top-left: `pcmanfm-qt` (Qt6); bottom-right: `thunar` (Gtk3).*

Note: In addition to the applications installed in the "Base dependencies"
section, the following packages were used for the above screenshots.

[scripts/install-test-clients.sh](scripts/install-test-clients.sh)

```
  gnome-text-editor     # To check Gtk4 theme
  mousepad              # To check Gtk3 theme
  thunar                # To check Gtk3 icons
```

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

![](img/3-c-010.png)\
*Figure 3-c-010: Setting "style" in Qt Configuration Tool (`qt6ct`).*

![](img/3-c-011.png)\
*Figure 3-c-011: Setting icon theme in `qt6ct`.*

![](img/3-c-012.png)\
*Figure 3-c-012: Setting kvantum theme in Kvantum Manager (`kvantummanager`).*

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

![](img/3-c-014.png)\
*Figure 3-c-014: Center: `labwc-tweaks` (Qt6); top-right: `mousepad` (Gtk3)
with themes set. Gtk3 is using `Adwaita-dark`, Qt6 is using `KvGnomeDark` and
labwc is using `labTeallach`.*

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

![](img/3-c-020.png)
*Figure 3-c-020: Showing launcher `wmenu` along the top edge.*

### Panel

There is not yet any persistent indication of which applications are running.
The installation of a panel is a simple solution to this short-coming. For this
desktop, `xfce4-panel` will be used as it is widely packagedi, easy to setup
and follows the system wide Gtk theme and therefore blends in well without
furthing tweaking.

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

![](img/3-c-030.png)\
*Figure 3-c-030: `xfce4-panel` with default configuration. Panel1 along the top
has the applications menu open.*

![](img/3-c-031.png)\
*Figure 3-c-031: The `xfce4-panel` context menu has been opened by right-
clicking on the panel. The panel can be configured by selecting "Panel
Preferences".*

![](img/3-c-032.png)\
*Figure 3-c-032: The `xfce4-panel` is being configured. Panel1 has been
removed.  Panel2 has been changed to only show items "Window Buttons" and
"Clock" with separators to space out the items. The first separator has
`Expand` enabled so that the clock is positioned at the far right.*

### Window switching

![](img/3-c-040.png)\
*Figure 3-c-040: Default window-switcher On Screen Display (OSD) at the centre
of the screen. This is shown when cycling windows by pressing Alt-Tab.*

### Conclusion

At this point, "Desktop One" has been built. Applications can be launched from
the root menu, GTK and Qt applications share a broadly consistent appearance,
and a panel shows the state of open applications.

Configuration has been kept deliberately minimal, with little abstraction, to
make it easier to understand how the various components fit together.

Although it may feel like there were quite a few steps involved in building
this desktop, almost everything can be recreated from the command line. The
only exception is selecting the Kvantum style in `qt6ct`.

From the `desktop-one/` directory, run:

1. `./bootstrap.sh`
2. `cp rc.xml menu.xml autostart environment ~/.config/labwc/`

The configuration files are reproduced below for references:

[desktop-one/bootstrap.sh](desktop-one/bootstrap.sh)

```
#!/usr/bin/env bash

gsettings set org.gnome.desktop.interface gtk-theme 'Adwaita-dark'
gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
gsettings set org.gnome.desktop.interface icon-theme 'Papirus-Dark'

gsettings set org.gnome.desktop.interface font-name 'DejaVu Sans 10'
gsettings set org.gnome.desktop.interface document-font-name 'DejaVu Serif 10'
gsettings set org.gnome.desktop.interface monospace-font-name 'DejaVu Sans Mono 10'

gsettings set org.gnome.desktop.wm.preferences titlebar-font 'DejaVu Sans 10'

kvantummanager --set KvGnomeDark
```

[desktop-one/rc.xml](desktop-one/rc.xml)

```
<labwc_config>
  <theme>
    <name>labTeallach</name>
    <icon>Papirus-Dark</icon>
  </theme>
  <keyboard>
    <default />
    <keybind key="Super_L" onRelease="yes">
      <action name="Execute" command="wmenu-run" />
    </keybind>
  </keyboard>
</labwc_config>
```

[desktop-one/autostart](desktop-one/autostart)

```
swaybg -c '#141414' &
xfce4-panel &
```

[desktop-one/menu.xml](desktop-one/menu.xml)

```
<openbox_menu>
<menu id="root-menu">
  <menu id="Applications" label="Applications" execute="labwc-menu-generator -p -n" />
  <separator />
  <item label="Reconfigure" name.action="Reconfigure" />
  <item label="Exit" name.action="Exit" />
</menu>
</openbox_menu>
```

[desktop-one/environment](desktop-one/environment)

```
QT_QPA_PLATFORMTHEME=qt6ct
```

![](img/3-c-041.png)\
*Figure 3-c-040: The final state of Desktop One.*

With this foundation in place, more sophisticated aspects of desktop crafting
will be explored in the next section.

## 3.d - Desktop Two

For this second desktop, a more sophisticated desktop will be created
containing all the conveniences execpted in a daily driver.

Some supporting scripts will be introduced taking the setup beyond mere static
configuration files. Assuming that `~/bin/` is in your `$PATH`, these can be
installed with `make install` from the repo toplevel directory. Alternatively,
just manually copy them to somewhere in `$PATH`. Without these scripts
installed, the desktop will not function.

All the scripts have the prefix `desktop-util-` or `desktop-pipemenu-` for easy
for removal later, should you wish to.

### Palette

TODO: Palette based on https://github.com/NLKNguyen/papercolor-theme

![](assets/swatch-eeeeee.png) ![](assets/swatch-444444.png) ![](assets/swatch-eeeeee.png) ![](assets/swatch-af0000.png) ![](assets/swatch-008700.png) ![](assets/swatch-5f8700.png) ![](assets/swatch-0087af.png) ![](assets/swatch-878787.png) ![](assets/swatch-005f87.png) ![](assets/swatch-764e37.png) ![](assets/swatch-bcbcbc.png) ![](assets/swatch-d70000.png) ![](assets/swatch-d70087.png) ![](assets/swatch-8700af.png) ![](assets/swatch-d75f00.png) ![](assets/swatch-d75f00.png) ![](assets/swatch-4c7a5d.png) ![](assets/swatch-005faf.png)

### Menu

For this desktop, a menu similar to that of BunsenLabs will be created.

To hide any application you do not wish to see in the menu, add the filename of
the desktop-entry to a file and pass that to `labwc-menu-generator` via the
`-i` option.

To discover the filename of a desktop entry, run `labwc-menu-generator -d` and
you will see the name as a comment just before the item. For example,
`<!-- xfce4-about.desktop -->` just above "About Xfce".

### Themes

TODO: Foot theme /usr/share/foot/themes/paper-color-light
TODO: Compositor theme: labGutterSnipe
TODO: Kvantum theme: KvGutterSnipe
TODO: Gtk theme: Adwaita
TODO: Icon theme: Zafiro
TODO: Give further thought to visual language. Explore areas like drop-shadows where it is challenging to achieve consistency.

### Panel

TODO: Use ironbar

### Window switching

### Conclusion

## 3.d - Desktop Three

This work on this desktop has not started yet, but early thoughts include:

- Palette based on Catppuccin-mocha-blue
- Kvantum theme: https://github.com/catppuccin/kvantum (catppuccin-mocha-blue)
- Gtk theme: AUR catppuccin-gtk-theme-mocha (catppuccin-mocha-blue-standard+default)
- Build compositor theme from scratch
- Crystal dock
- Rofi applets

# EPILOGUE

In this section, functionality and capability are explored at a deeper level.

## 4.1 Theming

This section contains additional notes on theming. See also section 2.d.

### Qt

Kvantum is a theming engine for Qt Widgets. It provides a style plugin that can
render widgets using themes defined through SVG artwork and configuration
files. Unlike qt6ct, Kvantum is not primarily a general configuration utility.
Its purpose is to provide the actual visual rendering of QWidgets: buttons,
menus, scrollbars, checkboxes, tabs and other interface elements.

Kvantum includes a theme manager for selecting and configuring themes. It
offers considerably more control over the visual appearance of Qt Widgets than
simply selecting a conventional built-in Qt style or breeze.

There is another distinction worth explaining in the context of desktop
crafting: not all Qt6 applications use the same widget and styling system.

Qt6 provides two principal approaches to building graphical desktop interfaces:

1. Qt Widgets (QWidgets): The traditional, imperative widget toolkit, where
   applications are built from conventional controls such as QPushButton,
   QLineEdit, QComboBox and QMenu.
2. Qt Quick (QML): A more modern, declarative UI technology where interfaces
   are described using QML and constructed from Qt Quick components such as
   Button, TextField, Slider and Menu.

They have different rendering and styling mechanisms. Kvantum, for example,
styles Qt Widgets applications but does not provide a corresponding style for
Qt Quick Controls.

Consequently, configuring a Qt Widgets style does not guarantee that all Qt
applications will share the same appearance.

The style of Qt Quick Controls will not be covered in this book.

### Universal Packaging

Linux applications can also be distributed using universal packaging formats
such as Flatpak and Snap.

These formats bundle an application's dependencies, or provide access to
defined runtimes, reducing reliance on libraries installed by the underlying
distribution. This can make applications easier to distribute across different
Linux distributions.

However, universal packaging introduces some additional considerations when
building a desktop. Applications may have different access to host resources,
and their integration with desktop themes, icons, fonts and other services can
vary.

