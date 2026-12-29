# brex

A Rex client for Linux with its own window.

## Language

**App window**:
brex's own window on the desktop. It shows one **Session**.
_Avoid_: window on its own

**Window**:
One Rex window of a **Session**, holding one or more **Blocks**. The tab bar shows each as a tab.
_Avoid_: using it for the **App window**

**Block**:
One pane of a **Window**, usually a terminal.
_Avoid_: pane, split

**Focus**:
The **Block** that receives the keys. Rex keeps one per session, shared by all its clients.
_Avoid_: active block, selection

**Session**:
A named set of **Windows** that Rex keeps running. An **App window** shows one at a time.
_Avoid_: workspace, project

**Contents**:
What an **App window** shows of its **Session**: the tab bar and the active **Window**'s **Blocks**. The **Session picker** can cover it.
_Avoid_: screen, view, layout

**Session picker**:
The list in an **App window** for opening, creating and switching **Sessions**.
_Avoid_: session list, switcher

**Last session**:
The **Session** that an **App window** most recently opened or switched to.
_Avoid_: recent session, default session

**Status record**:
One thing a program in a **Block** says about itself: working, blocked, done or failed. Rex keeps it.
_Avoid_: status event, notification

**Status mark**:
The shape at a tab's end that shows the most urgent **Status record** of its **Window**.
_Avoid_: badge, indicator, spinner

**Header**:
The strip along a **Block**'s top with its program, folder and buttons.
_Avoid_: title bar, toolbar

**Path label**:
The one or two letters brex draws over a path on screen. Typing them chooses that path.
_Avoid_: hint, tag, mark

**Look**:
How much room brex gives what it draws: Compact, the default, or Comfortable.
_Avoid_: theme, which is only about colors
