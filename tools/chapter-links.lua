-- Manuscript links name a sibling chapter and a section. The print edition
-- combines chapters into one document, while Pages serves a file per chapter.
function Link(link)
  local chapter, section = link.target:match("^(%d+[%w%-_]*)%.md(#.+)$")
  if not chapter then return end
  if FORMAT == "docx" then
    link.target = section
  elseif FORMAT:match("html") then
    link.target = chapter .. ".html" .. section
  end
  return link
end
