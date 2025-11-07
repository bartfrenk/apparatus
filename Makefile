##
## Apparatus
#
# @file
# @version 0.1

install:
	uv build
	pipx install -f $$(ls dist/apparatus-*.*.*.tar.gz | sort -V | tail -n 1)

# end
