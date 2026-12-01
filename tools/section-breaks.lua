-- Start each chapter, appendix, and bibliography on a fresh Word page.
-- The first chapter follows the title in Word and the contents page in PDF.
local break_before_section = false

local function header(heading)
  if heading.level ~= 1 then return end
  local page_break = break_before_section
  break_before_section = true
  if page_break then
    return {pandoc.RawBlock("openxml",
      '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'), heading}
  end
end

function Pandoc(doc)
  if FORMAT ~= "docx" then return end
  break_before_section = doc.meta["print-edition"] ~= nil
  return doc:walk({Header = header})
end
