#include <iostream>
#include <fstream>
#include <cstdint>
#include <string>
#include <vector>


struct State{
    unsigned short ef;
    unsigned short ct;
    unsigned short ms;

    State(unsigned short e, unsigned short c, unsigned short m) : ef(e), ct(c), ms(m) {};
    State() : ef(0), ct(0), ms(267) {};
};
struct Move{
    unsigned short face;
    unsigned short mod;

    Move(unsigned short f, unsigned short m): face(f), mod(m) {}; 
};
struct ComposedMove{
    unsigned short face1;
    unsigned short face2;
    unsigned short mod1;
    unsigned short mod2;
    bool is_composed;
    ComposedMove(unsigned short f, unsigned short m): face1(f), mod1(m), face2(9), mod2(9), is_composed(false) {};
    ComposedMove(unsigned short f1, unsigned short m1, unsigned short f2, unsigned short m2): face1(f1), mod1(m1), face2(f2), mod2(m2), is_composed(true) {};

};

const size_t MAX_MS = 495;
const size_t MAX_CT = 2187;
const size_t MAX_EF = 2048;

unsigned short ef_lookup[MAX_EF][6][3];
unsigned short ct_lookup[MAX_CT][6][3];
unsigned short ms_lookup[MAX_MS][6][3];

bool loadLookupFile(const std::string& filename, uint16_t lookup[][6][3], int MAX_COORD);
void writeDistancesToFile(const std::vector<uint8_t>& distances, const std::string& filename);

void apply_move(State* s, Move* m);
void apply_inverse(State* s, Move* m);
void apply_composed_move(State* s, ComposedMove* m);
void apply_composed_inverse(State*s, ComposedMove* m);
size_t state_to_index(State* m);

const size_t size = static_cast<size_t>(MAX_EF) * static_cast<size_t>(MAX_MS) * static_cast<size_t>(MAX_CT);
std::vector<uint8_t> found;





int main() {
    if (!loadLookupFile("ef_lookup", ef_lookup, MAX_EF)) {
        std::cerr << "Failed to load ef_lookup" << std::endl;
        return 1;
    }
    
    if (!loadLookupFile("ct_lookup", ct_lookup, MAX_CT)) {
        std::cerr << "Failed to load ct_lookup" << std::endl;
        return 1;
    }
    
    if (!loadLookupFile("ms_lookup", ms_lookup, MAX_MS)) {
        std::cerr << "Failed to load ms_lookup" << std::endl;
        return 1;
    }




    //we have successfully loaded our lookup tables.


    //simple moves
    std::vector<ComposedMove> moves;
    for(unsigned short mod = 0; mod < 3; mod ++){
        for(unsigned short face = 0; face < 6; face ++){
            if(face != 4 && mod != 1){moves.emplace_back(face, mod);}
            
        }
    }

    //composed moves
    
    for(unsigned short face = 0; face < 2; face ++){
        moves.emplace_back(face, 0, face+2, 0);
        moves.emplace_back(face, 2, face+2, 2);
        moves.emplace_back(face, 2, face+2, 0);
        moves.emplace_back(face, 0, face+2, 2);
            
    }
    



    //now we write our dreadful BFS
    

    //we initialize the found array


    try {
        found.resize(size, 255); // Allocate



    } catch (const std::bad_alloc& e) {
        std::cout << "Memory allocation failed: " << e.what() << std::endl;
        return 1;
    } catch (const std::length_error& e) {
         std::cout << "Vector size error: " << e.what() << std::endl;
        return 1;
    }
    


    std::vector<State> current_states;
    current_states.emplace_back();
    found[state_to_index(&current_states[0])] = 0;
    int states_added(1);
    uint8_t depth(0);
    size_t estimate_size(0);
    long counter(0);

    std::vector<State> new_states;


    while (states_added != 0){
        depth += 1;
        std::cout << "starting at depth " << static_cast<int>(depth) << std::endl;

        
        
        new_states.clear();

        //new_states.reserve(estimate_size);

        states_added = 0;
        counter = 0;

        for(State s : current_states){

            for(ComposedMove m : moves){


                apply_composed_move(&s, &m);


                if(found[state_to_index(&s)] == 255){


                    found[state_to_index(&s)] = depth;
                    new_states.emplace_back(s.ef, s.ct, s.ms);
                    states_added += 1;

                }
                apply_composed_inverse(&s, &m);
            }
            if(states_added > counter*10000000){
                counter += 1;
                std::cout << ".";
            }
        }
        std::cout << std::endl <<  "found " << states_added << " elements at depth " << static_cast<int>(depth) << std::endl;
        current_states.swap(new_states);


        

    }

    std::cout << "didnt find anything new at depth" << static_cast<int>(depth)  << std::endl;

    writeDistancesToFile(found, "stage12");


    return 0;
}

void apply_move(State* s, Move* m){
    s->ef = ef_lookup[s->ef][m->face][m->mod];
    s->ct = ct_lookup[s->ct][m->face][m->mod];
    s->ms = ms_lookup[s->ms][m->face][m->mod];
}

void apply_composed_move(State* s, ComposedMove* m){
    s->ef = ef_lookup[s->ef][m->face1][m->mod1];
    s->ct = ct_lookup[s->ct][m->face1][m->mod1];
    s->ms = ms_lookup[s->ms][m->face1][m->mod1];

    if(m->is_composed){
        s->ef = ef_lookup[s->ef][m->face2][m->mod2];
        s->ct = ct_lookup[s->ct][m->face2][m->mod2];
        s->ms = ms_lookup[s->ms][m->face2][m->mod2];
    }
}

void apply_inverse(State* s, Move* m){
    size_t new_mod(1);
    if (m->mod == 0) new_mod = 2;
    if (m->mod == 2) new_mod = 0;

    s->ef = ef_lookup[s->ef][m->face][new_mod];
    s->ct = ct_lookup[s->ct][m->face][new_mod];
    s->ms = ms_lookup[s->ms][m->face][new_mod];
}
void apply_composed_inverse(State* s, ComposedMove* m){
    size_t new_mod(1);
    if (m->mod1 == 0) new_mod = 2;
    if (m->mod1 == 2) new_mod = 0;

    s->ef = ef_lookup[s->ef][m->face1][new_mod];
    s->ct = ct_lookup[s->ct][m->face1][new_mod];
    s->ms = ms_lookup[s->ms][m->face1][new_mod];

    if(m->is_composed){
        new_mod = 1;
        if (m->mod2 == 0) new_mod = 2;
        if (m->mod2 == 2) new_mod = 0;

        s->ef = ef_lookup[s->ef][m->face2][new_mod];
        s->ct = ct_lookup[s->ct][m->face2][new_mod];
        s->ms = ms_lookup[s->ms][m->face2][new_mod];
    }
}
size_t state_to_index(State* m){
    return m->ef * MAX_CT * MAX_MS + m->ct * MAX_MS + m->ms;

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
    
    // Process groups of 4 elements at a time
    for (size_t i = 0; i < distances.size(); i += 4) {
        uint8_t byte = 0;
        
        // Pack up to 4 elements into a single byte (2 bits each)
        for (size_t j = 0; j < 4 && (i + j) < distances.size(); ++j) {
            // Calculate distance % 4 (only need 2 bits)
            uint8_t value = distances[i + j] % 4;
            
            // Shift to the right position and insert into the byte
            // j=0: bits 0-1, j=1: bits 2-3, j=2: bits 4-5, j=3: bits 6-7
            byte |= (value << (j * 2));
        }
        
        // Write the byte to the file
        outFile.write(reinterpret_cast<char*>(&byte), sizeof(byte));
    }
    
    outFile.close();
    std::cout << "Successfully wrote " << distances.size() << " distances to " << filename << std::endl;
}