#include <iostream>
#include <fstream>
#include <cstdint>
#include <string>
#include <vector>


struct State{
    unsigned short epm;
    unsigned short cp;
    unsigned short msp;


    State(unsigned short e, unsigned short c, unsigned short m) : epm(e), cp(c), msp(m){};
    State() : epm(0), cp(0), msp(0) {};
};
struct Move{
    unsigned short face;
    unsigned short mod;

    Move(unsigned short f, unsigned short m): face(f), mod(m) {}; 
};


const size_t MAX_EPM = 40320;
const size_t MAX_CP = 40320;
const size_t MAX_MSP = 24;
const size_t MAX_MSPHALF = 12;

unsigned short epm_lookup[MAX_EPM][6][3];
unsigned short cp_lookup[MAX_CP][6][3];
unsigned short msp_lookup[MAX_MSP][6][3];

bool loadLookupFile(const std::string& filename, uint16_t lookup[][6][3], int MAX_COORD);
void writeDistancesToFile(const std::vector<uint8_t>& distances, const std::string& filename);

void apply_move(State* s, Move* m);
void apply_inverse(State* s, Move* m);
size_t state_to_index(State* m);
State index_to_state(size_t index);

const size_t size = static_cast<size_t>(MAX_EPM) * static_cast<size_t>(MAX_CP) * MAX_MSPHALF; 
std::vector<uint8_t> found;





int main() {
    if (!loadLookupFile("epm_lookup", epm_lookup, MAX_EPM)) {
        std::cerr << "Failed to load epm_lookup" << std::endl;
        return 1;
    }
    
    if (!loadLookupFile("cp_lookup", cp_lookup, MAX_CP)) {
        std::cerr << "Failed to load cpm_lookup" << std::endl;
        return 1;
    }
    if (!loadLookupFile("msp_lookup", msp_lookup, MAX_MSP)) {
        std::cerr << "Failed to load cpm_lookup" << std::endl;
        return 1;
    }


    
    Move B2(2,1);
    State s = index_to_state(11809708718);
    apply_move(&s, &B2);
    std::cout << state_to_index(&s) << std::endl;




    //we have successfully loaded out lookup tables.
    std::vector<Move> moves;
    for(unsigned short face = 0; face < 6; face ++){

        if(face == 1 || face == 3){
            moves.emplace_back(face, 0);
            moves.emplace_back(face, 2);
        }
        else if(face == 4){
            continue;
        }
        else{
            moves.emplace_back(face, 1);
        }
            
    }

    std::cout << moves.size() << std::endl;

    try {
        found.resize(size, 255); // *12 because the last factor isnt really 24



    } catch (const std::bad_alloc& e) {
        std::cout << "Memory allocation failed: " << e.what() << std::endl;
        return 1;
    } catch (const std::length_error& e) {
         std::cout << "Vector size error: " << e.what() << std::endl;
        return 1;
    }
    

    State solved;
    
    found[state_to_index(&solved)] = 0;
    size_t states_added(1);
    int depth(0);
    size_t counter(0);
    size_t ten_million = 10000000;
    

    while (states_added != 0){
        states_added = 0;
        depth += 1;
        counter = 0;
        std::cout << "starting at depth " << static_cast<int>(depth) << std::endl;


        for(size_t i = 0; i < size; i ++){

            if(found[i] == depth - 1){

                State s = index_to_state(i);

                for(Move m : moves){


                    apply_move(&s, &m);
                    size_t index(state_to_index(&s));

    
    
                    if(found[index] == 255){
    
    
                        found[index] = depth;
                        states_added += 1;

                        if(index == 11812613484){
                            std::cout << "found from " << i << " with move :" << m.face << " " << m.mod  << std::endl;
                        }
                        else if(index == 11809708717){
                            std::cout << "found " << m.face << " " << m.mod  << std::endl;
                        }
                        else if(index == 12105214920){
                            std::cout << "found hte before L move  " << m.face << " " << m.mod  << std::endl;
                        }
    
                    }
                    apply_inverse(&s, &m);
                }


            }
            if(states_added / ten_million > counter){
                counter += 1;
                std::cout << ".";
            }
            
        }
        std::cout << std::endl <<  "found " << states_added << " elements at depth " << static_cast<int>(depth) << std::endl;

        

    


        

    }

    std::cout << "didnt find anything new at depth" << static_cast<int>(depth)  << std::endl;

    writeDistancesToFile(found, "stage34");


    return 0;
}

void apply_move(State* s, Move* m){
    s->epm = epm_lookup[s->epm][m->face][m->mod];
    s->cp = cp_lookup[s->cp][m->face][m->mod];
    s->msp = msp_lookup[s->msp][m->face][m->mod];
}
void apply_inverse(State* s, Move* m){
    size_t new_mod(1);
    if (m->mod == 0) new_mod = 2;
    if (m->mod == 2) new_mod = 0;

    s->epm = epm_lookup[s->epm][m->face][new_mod];
    s->cp = cp_lookup[s->cp][m->face][new_mod];
    s->msp = msp_lookup[s->msp][m->face][new_mod];
}
size_t state_to_index(State* m){

    return m->epm * MAX_CP * MAX_MSPHALF + m->cp * MAX_MSPHALF + m->msp / 2;

}
State index_to_state(size_t index){
    unsigned short new_msp = index % MAX_MSPHALF;
    index /= MAX_MSPHALF;
    unsigned short new_cp = index % MAX_CP;
    unsigned short new_epm = index / MAX_CP;

    if (new_cp % 2 == new_epm % 2){
        new_msp = 2*new_msp;
    }
    else{
        new_msp = 2*new_msp +1;
    }
    return State(new_epm, new_cp, new_msp);
}

bool loadLookupFile(const std::string& filename, uint16_t lookup[][6][3], int MAX_COORD) {
    // Open the file in binary mode
    std::ifstream file(filename, std::ios::binary);
    if (!file.is_open()) {
        std::cerr << "Failed to open file: " << filename << std::endl;
        return false;
    }

    // Get file size
    file.seekg(0, std::ios::end);
    std::streamsize fileSize = file.tellg();
    file.seekg(0, std::ios::beg);

    // Check if file size is a multiple of 2 bytes
    if (fileSize % 2 != 0) {
        std::cerr << "Invalid file format: file size is not a multiple of 2 bytes" << std::endl;
        return false;
    }

    // Calculate expected file size based on our array dimensions
    size_t expectedSize = MAX_COORD * 6 * 3 * sizeof(uint16_t);
    if (fileSize != expectedSize) {
        std::cerr << "Warning: File size doesn't match expected size. Expected: " << expectedSize 
                  << ", Actual: " << fileSize << std::endl;
        // Continue anyway, reading what we can
    }

    // Create a buffer to read 2-byte values
    uint16_t value;
    size_t index = 0;

    // Read and process each 2-byte value
    while (file.read(reinterpret_cast<char*>(&value), sizeof(value)) && index < MAX_COORD * 6 * 3) {
        // Calculate 3D coordinates
        int mod = index % 3;
        int face = (index / 3) % 6;
        int coord = (index / 3) / 6;

        // Make sure we don't go out of bounds
        if (coord < MAX_COORD) {
            lookup[coord][face][mod] = value;
        }

        index++;
    }

    if (!file.eof() && !file) {
        std::cerr << "Error reading file: " << filename << std::endl;
        return false;
    }

    return true;
}
void writeDistancesToFile(const std::vector<uint8_t>& distances, const std::string& filename) {
    std::ofstream outFile(filename, std::ios::binary);
    
    if (!outFile) {
        std::cerr << "Failed to open file for writing: " << filename << std::endl;
        return;
    }
    
    // Process groups of 2elements at a time
    for (size_t i = 0; i < distances.size(); i += 2) {
        uint8_t byte = 0;
        
        // Pack up to 2 elements into a single byte (4 bits each)
        for (size_t j = 0; j < 2 && (i + j) < distances.size(); ++j) {
            // Calculate distance % 16 (only need 4 bits)
            uint8_t value = distances[i + j] % 16;
            
            // Shift to the right position and insert into the byte
            // j=0: bits 0-1, j=1: bits 2-3, j=2: bits 4-5, j=3: bits 6-7
            byte |= (value << (j * 4));
        }
        
        // Write the byte to the file
        outFile.write(reinterpret_cast<char*>(&byte), sizeof(byte));
    }
    
    outFile.close();
    std::cout << "Successfully wrote " << distances.size() << " distances to " << filename << std::endl;
}