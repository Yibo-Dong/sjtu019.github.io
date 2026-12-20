# Turns _data/redirects.yml into small pages that forward old addresses to new ones.
module Jekyll
  class RedirectPages < Generator
    safe true
    priority :low

    def generate(site)
      (site.data["redirects"] || {}).each do |from, to|
        page = PageWithoutAFile.new(site, site.source, File.dirname(from), File.basename(from))
        page.content = ""
        page.data.merge!("layout" => "redirect", "redirect_to" => to, "sitemap" => false)
        site.pages << page
      end
    end
  end
end
