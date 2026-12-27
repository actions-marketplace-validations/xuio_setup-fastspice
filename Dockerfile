FROM scratch
ARG TARGETARCH
COPY image/${TARGETARCH}/ /usr/local/bin/
USER 65532:65532
WORKDIR /work
ENTRYPOINT ["/usr/local/bin/fastspice"]
CMD ["--version"]
