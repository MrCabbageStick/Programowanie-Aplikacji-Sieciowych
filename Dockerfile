FROM python:2.7

# Set working directory
WORKDIR /server

# Declare volume (actual mount happens at docker run)
VOLUME ["/server"]

# Expose all ports (Docker requires listing; this exposes the full range)
EXPOSE 1-65535

# Default command
CMD ["python"]