-- Chapters and appendices share manuscript links. Print combines them into
-- one document; the web edition flattens manuscript files into one directory.
function Link(link)
  local path, section = link.target:match("^([%w%./_%-]+)%.md(#.+)$")
  if not path then return end
  local chapter = path:match("([^/]+)$")
  if FORMAT == "docx" then
    link.target = section
  elseif FORMAT:match("html") then
    link.target = chapter .. ".html" .. section
  end
  return link
end
