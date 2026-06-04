SERVER_PORTS=$(\
    grep -rE 'PORT = ([0-9]*)' servers/*.py \
    | sed -E 's/.*PORT = ([0-9]+).*/\1/' \
    | sort -u \
    | tr '\n' ' '
)

echo "Ports: $SERVER_PORTS"

FORMATTED_PORTS=$(echo -n $SERVER_PORTS | sed -E 's/([0-9]+)/-p \1:\1/g')

echo $FORMATTED_PORTS

docker build -t pas_lab3 .

docker run -ti $FORMATTED_PORTS -v "$(pwd)/servers:/server" pas_lab3