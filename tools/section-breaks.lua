-- Start each chapter, appendix, and bibliography on a fresh Word page.
-- The first chapter follows the edition title on the opening page.
local seen_section = false

function Header(heading)
  if heading.level ~= 1 or FORMAT ~= "docx" then
    return
  end
  if seen_section then
    local page_break = pandoc.RawBlock("openxml",
      '<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
    return {page_break, heading}
  end
  seen_section = true
end
