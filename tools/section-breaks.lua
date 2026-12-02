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
  -- In print the Heading 1 style itself starts a page. An extra break
  -- paragraph can leave a blank sheet after a full preceding page.
  if FORMAT ~= "docx" or doc.meta["print-edition"] ~= nil then return end
  break_before_section = false
  return doc:walk({Header = header})
end
