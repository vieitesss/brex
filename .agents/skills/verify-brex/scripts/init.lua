-- Rex config for verification runs. brex itself only binds ctrl+shift+t, ctrl+shift+w and
-- ctrl+shift+s; every other action needs a binding from the user's config, so this has them.
local P = "ctrl+space>"

rex.bind(P .. "-", "pane.split", { direction = "down" })
rex.bind(P .. "v", "pane.split", { direction = "right" })
rex.bind(P .. "h", "pane.focus", { direction = "left" })
rex.bind(P .. "j", "pane.focus", { direction = "down" })
rex.bind(P .. "k", "pane.focus", { direction = "up" })
rex.bind(P .. "l", "pane.focus", { direction = "right" })
rex.bind(P .. "m", "pane.zoom")

rex.bind(P .. ".", "client.tab.next")
rex.bind(P .. ",", "client.tab.previous")
rex.bind(P .. "x", "client.tab.close")
rex.bind("ctrl+alt+1", "client.tab.goto", { index = 1 })
rex.bind("ctrl+alt+2", "client.tab.goto", { index = 2 })
rex.bind(P .. "r", "client.config.reload")
