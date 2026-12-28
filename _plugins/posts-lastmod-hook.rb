#!/usr/bin/env ruby
require 'open3'

Jekyll::Hooks.register :posts, :post_init do |post|
  dates, status = Open3.capture2('git', '--literal-pathspecs', 'log', '-2', '--format=%ai', 'HEAD', '--', post.path)
  abort "Cannot read history for #{post.path}" unless status.success?
  post.data['last_modified_at'] = dates.lines.first if dates.lines.size > 1
end

# Undated tabs otherwise get the build time in SEO tags and the sitemap.
Jekyll::Hooks.register :tabs, :post_init do |tab|
  date, status = Open3.capture2('git', '--literal-pathspecs', 'log', '-1', '--format=%ai', 'HEAD', '--', tab.path)
  abort "Cannot read history for #{tab.path}" unless status.success?
  tab.data['date'] = Time.parse(date) unless date.empty?
end
