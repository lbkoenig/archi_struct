views {
    systemContext AppA-context "Contexte A" { include AppA; include * -> AppA; include AppA -> *; autoLayout }
}