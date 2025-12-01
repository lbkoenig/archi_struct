!identifiers on

macros {
    system(id, name, description="", tags="") {
        %id = softwareSystem "%name" {
            description "%description"
            tags %tags
        }
    }
    rel(from, to, label, tags="") {
        %from -> %to "%label" {
            tags %tags
        }
    }
}