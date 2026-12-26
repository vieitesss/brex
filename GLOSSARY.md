# brex

A Rex client for Linux with its own window.

## Language

**Window**:
brex's own window on the desktop. It shows one session.
_Avoid_: using it for a Rex window, which is a **Tab**

**Tab**:
One Rex window of a session, holding one or more **Blocks**.
_Avoid_: window

**Block**:
One pane of a **Tab**, usually a terminal.
_Avoid_: pane, split

**Focus**:
The **Block** that receives the keys. Rex keeps one per session, shared by all its clients.
_Avoid_: active block, selection

**Session**:
A named set of **Tabs** that Rex keeps running. A **Window** shows one at a time.
_Avoid_: workspace, project

**Session picker**:
The list in a **Window** for opening, creating and switching **Sessions**.
_Avoid_: session list, switcher
